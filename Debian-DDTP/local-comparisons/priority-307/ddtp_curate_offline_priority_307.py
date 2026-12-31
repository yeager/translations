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
EXPECTED_SOURCE = {'firefox-esr-l10n-nl': '37ee3e0add79c283bb4e2fc1907a8cdb7cc764b56f8cb58795297489d32a9a51', 'libindirect-perl': 'b7df2221bb38188a6882c268299c7db4002a8c147b099021cfe2adfdaaca5b2c', 'php-net-smtp': '0a9966ffb70c29e1871247857d57f95c9fd40e2754d64944dcd69dd70f7076b3', 'bcache-tools': '7802791d9e84e1b9399857a507da296a124a297b893564fbfdb6413e98aa7ea2', 'hprof-conv': '732bc2facd7244b51148c0b2642ac993be3d5a208465183b7f9be28177a50018', 'node-cliui': '3b069770673a3aa50338a3a8b19eed09d1b9af21b5e0da50bf8e1594c281eb9b', 'cpupower-gui': '77ed550e71aefdfa93191e2f4004ee34c8070e391137ab8aa882e61c3191faeb'}  # gitleaks:allow (public source hashes)
TEXT = {'firefox-esr-l10n-nl': ['Nederländskt språkpaket för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbprogramteknik.', 'Detta paket innehåller den nederländska översättningen av Firefox ESR.']], 'libindirect-perl': ['Modul som varnar vid användning av syntax för indirekta objekt', ['När pragma-modulen indirect är aktiverad (eller avaktiverad, som vissa föredrar att säga, eftersom den slås på med no indirect) varnar den lexikalt för konstruktioner med syntax för indirekta objekt som kan ha smugit sig in i koden. Denna syntax anses numera skadlig eftersom tolkningen har många egenheter och användningen lätt leder till fel. När swoosh inte är definierad kompileras swoosh $x faktiskt till $x->swoosh.', 'Den varnar för närvarande inte för kärnfunktioner (print, say, exec eller system). Det kan ändras i framtiden, eller så kan varningarna läggas till som valfria funktioner som aktiveras genom att alternativ skickas till unimport.', 'indirect är inget källkodsfilter.']], 'php-net-smtp': ['PHP PEAR-modul som implementerar SMTP-protokollet', ['Implementerar SMTP-protokollet med hjälp av PEAR:s klass Net_Socket. Paketet php-net-smtp stöder standarden för SMTP-autentisering enligt RFC 2554 om du också installerar paketet php-auth-sasl. Net_SMTP stöder då flera autentiseringsmetoder som DIGEST-MD5, CRAM-MD5, LOGIN och PLAIN.']], 'bcache-tools': ['Användarverktyg för bcache', ['Bcache gör det möjligt att använda SSD-enheter för att cachelagra andra blockenheter.', 'Dokumentation för körningsgränssnittet finns i kärnans källkod i Documentation/bcache.txt.', 'Detta paket innehåller udev-regler, stöd för initramfs och verktyg för att skapa en ny bcache samt inspektera befintliga bcache-partitioner.']], 'hprof-conv': ['HPROF-konverterare', ['Verktyget hprof-conv konverterar HPROF-filen som genereras av Android SDK-verktygen till ett standardformat så att du kan visa filen i ett profileringsverktyg efter eget val.']], 'node-cliui': ['Skapa komplexa kommandoradsgränssnitt med flera kolumner enkelt', ['Tillhandahåller ett enkelt domänspecifikt språk (DSL) för layout, som påminner om HTML med elementen div och span, för att enkelt skapa kommandoradsgränssnitt (CLI).', 'Detta paket innehåller också jackspeak, en mycket strikt argumenttolk.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'cpupower-gui': ['Grafiskt verktyg för att ändra processorns frekvens', ['Verktyget kan ändra processorns arbetsfrekvens för varje kärna separat. Dessutom kan processorns frekvensregulator ändras. Programmet kan upptäcka kärnor som är frånkopplade och visar bara tillgängliga kärnor. En kärna som inte stöder frekvensskalning visas inte heller. Det finns också ett alternativ för att tillämpa samma inställningar på alla kärnor samtidigt. För att tillämpa inställningarna måste användaren vara lokal och aktiv samt tillhöra gruppen sudo. Lokala och aktiva användare som inte tillhör gruppen måste autentisera sig som administratör för att tillämpa inställningarna.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
