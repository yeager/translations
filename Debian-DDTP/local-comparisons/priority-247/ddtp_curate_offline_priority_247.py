#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'printer-driver-cjet': 'ae074a3407cd4dba4cef4b2348ee5b0628f38338ee3eca800606b35faf2eb14b', 'qemu-system-riscv': 'aecdc6519540af9637b10d04c37bbde63aed63e90bdb1c06720808aaacf34eab', 'simplescreenrecorder': 'b93a907d5931259f50e8053a91d6fb75fbe70d411c2d2089c05799f99c3ab267', 'id3': '49e38e287f3daae7d58240f11ca96b96f24feb4ee9c7ac0c5485377c16b675db', 'libogg-dev': '39308d962ca3fdc28aa8b6827d9d6dc30b0f448ccdf6436119971ff02d06532e', 'gnome-robots': '4d9f5bc671af87a4c6ae562766a9628440934dd276439a220c41cd7aa79653a3', 'libsemver-java': '806b9008ad69bd9a8fcd348369a56d4a3f95847803e0319f49601ade8ea9fa0f'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'printer-driver-cjet': ['Skrivardrivrutin för Canon LBP-laserskrivare', ['CJET filtrerar skrivardata från stdin till stdout och konverterar HP PCL:s (Printer Command Language) escape-sekvenser och datastrukturer, till exempel teckensnittshuvuden, till motsvarande i CaPSL.', 'CaPSL står för Canon Printing System Language. Det är en uppsättning styrkommandon som utvecklats för Canons europeiska språkskrivare. CaPSL användes i Canons exportmodeller, såsom serierna LBP-8markIII och LBP-4. Canons äldre japanska modeller, såsom LBP-A404 GII, som har LIPS-III som standardkommando, har vanligtvis ett läge för CaPSL-emulering.']], 'qemu-system-riscv': ['QEMU-binärfiler för fullständig systememulering (riscv)', ['QEMU är en snabb processoremulator. Detta paket stöder för närvarande riscv-emulering. Genom dynamisk översättning uppnår det rimlig hastighet samtidigt som det är lätt att porta till nya värdprocessorer.', 'Detta paket innehåller binärfilerna för fullständig systememulering av följande riscv-maskinvara, riscv32 och riscv64.']], 'simplescreenrecorder': ['Funktionsrik skärminspelare för X11 och OpenGL', ['Simple Screen Recorder är trots sitt namn en mycket funktionsrik skärminspelare. Namnet återspeglar att den är enkel att använda, till skillnad från många andra tillgängliga fria skärminspelningsprogram. Den kan enkelt konfigureras för att börja spela in från ett intuitivt guidebaserat gränssnitt.', 'Den kan spela in hela skärmen eller en del av den direkt. Inspelningen kan pausas och återupptas när som helst. Många olika filformat och kodekar stöds. För att göra en X11-inspelning behöver du bara markera ett område i rotfönstret med musen, välja en utdatafil och starta inspelningen med musen eller en snabbtangent.', 'Det har ett Qt-baserat grafiskt användargränssnitt.', 'Programmets komplexitet märks i dess kraftfulla funktioner. Det gör det möjligt att spela in X11-skärmområden och OpenGL-program i helskärmsläge, inklusive ljud med stöd för ALSA, PulseAudio, JACK och OSS. Det använder libavformat för att koda det inspelade materialet i olika videoformat. Det går att skala den inspelade videon och konfigurera kodningskvaliteten för den valda kodeken direkt i användargränssnittet.', 'Detta paket innehåller huvudprogrammet.']], 'id3': ['Redigerare för ID3-taggar', ['Ett kommandoradsbaserat program som kan lista, ändra eller ta bort ID3-taggar i en fil. ID3-taggar är ett sätt att identifiera strömmande musikfiler. I en tagg kan du lagra artist, album, titel, spår, år och genre samt en kommentar på 28 tecken.']], 'libogg-dev': ['Utvecklingsfiler för Ogg-bitströmsbiblioteket', ['Paketet libogg-dev innehåller de headerfiler och den dokumentation som behövs för att utveckla program med libogg.']], 'gnome-robots': ['Förbättrad version av det gamla BSD-spelet Robots', ['GNOME Robots är ett spel där du försöker undvika en grupp kringströvande robotar som av någon oförklarlig anledning försöker döda dig. Det bygger på det textbaserade spelet Robots som finns på ett antal UNIX-system.']], 'libsemver-java': ['Java-implementering av SemVer-specifikationen', ['jsemver tillhandahåller ett API för att tolka, skapa och jämföra versionsnummer enligt specifikationen för semantisk versionering (http://semver.org).']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
