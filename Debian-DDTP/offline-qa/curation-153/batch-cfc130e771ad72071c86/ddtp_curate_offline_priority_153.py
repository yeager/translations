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
EXPECTED_SOURCE = {'libavdevice63': '2df2aa9f7236e5eda2728deb80223f614df760a943f870dd8ea0a521857f458c', 'php8.6-memcache': 'd757b629d6567400090b7b29f0cd7f95a869086b7d648d7a900aa3106e7ef2f5', 'endeavour': '8f84f5bf982e1caf9968a189ce0079d9581e1387b9528a7c26c11ec06eb6c84e', 'hwinfo': '94ef890019971d96924ce4f41819813cf5a1e20fd82ea62e0e6dc4dd4f28750c', 'python3-ipython': '59d3d1ec5f72997342df4ca158102df3bd1ab5916a852f52f32ed75a2614b83f', 'libecap3': 'cb62ec63d1d4c119bec98820ca7d69dd41697fba19643fc240ff017ab6573f9e'}  # gitleaks:allow - public source SHA256
TEXT = {'libavdevice63': ['FFmpeg-bibliotek för in- och utenheter – körningsfiler', ['FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, omkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från de mest obskyra gamla formaten till de allra senaste.', 'Detta bibliotek tillhandahåller ett allmänt ramverk för att hämta data från och återge data till många vanliga multimedieenheter. Det stöder flera in- och utenheter, däribland Video4Linux2, VfW, DShow och ALSA.', 'Detta paket innehåller körningsfilerna.']], 'php8.6-memcache': ['Memcache-insticksmodul för PHP', ['Memcached är en cachedemon som utformats särskilt för dynamiska webbapplikationer för att minska databasbelastningen genom att lagra objekt i minnet.', 'Denna utökning låter dig arbeta med memcached via praktiska objektorienterade och procedurbaserade gränssnitt i dina PHP 5-program.', 'Detta är en uppdaterad version för PHP 7 med icke-blockerande in- och utmatning, hämtad från https://github.com/websupport-sk/pecl-memcache.']], 'endeavour': ['Minimalistisk personlig uppgiftshanterare för GNOME', ['Endeavour är en enkel personlig uppgiftshanterare utformad för att passa perfekt in i GNOME-skrivbordet. To Do har byggts från grunden för att integreras sömlöst med GNOME-skrivbordsmiljön och låter dig vara så produktiv som du vill.', 'Endeavour var tidigare känt som GNOME Todo.']], 'hwinfo': ['System för maskinvaruidentifiering', ['hwinfo är verktyget för maskinvaruidentifiering som används i SuSE Linux.', 'I Debian Edu (Skolelinux) har hwinfo gett bättre resultat än discover vid identifiering av mus, tangentbord och bildskärm.', 'hwinfo samlar in information om den maskinvara som finns installerad i ett system. libhd innehåller bland annat information om cdrom, zip, disketter, diskar och partitioner, nätverkskort, grafikkort, bildskärm, kamera, mus, ljud, PPPoE, ISDN, modem, skrivare, skanner, BIOS, CPU, USB, minne och SMP.', 'Detta paket innehåller inte binärfilerna hwscan, hwscand och hwscanqueue. Om du anser att en eller flera av dessa bör ingå i paketet ska du kontakta underhållaren på hwinfo@packages.debian.org.']], 'python3-ipython': ['Utökat interaktivt Python-skal (Python 3)', ['IPython kan användas som ersättning för standardskalet i Python eller som en komplett arbetsmiljö för vetenskaplig beräkning (som Matlab eller Mathematica) tillsammans med de vanliga vetenskapliga och numeriska Python-verktygen. Det stöder dynamisk objektinspektion, numrerade in- och utmatningsprompter, ett makrosystem, sessionsloggning, återställning av sessioner, fullständig åtkomst till systemets skal, utförliga och färglagda rapporter med stackspår, automatiska parenteser och automatisk citering. Det kan också bäddas in i andra Python-program.', 'Detta paket innehåller bakänden för terminalskalet för Python 3. Installera ipython3 för själva gränssnittet.']], 'libecap3': ['eCAP-bibliotek', ['eCAP är ett programvarugränssnitt som låter ett nätverksprogram, exempelvis en HTTP-proxy eller en ICAP-server, överlåta innehållsanalys och anpassning åt en laddningsbar modul. För varje tillämpligt protokollmeddelande som behandlas skickar ett eCAP-aktiverat värdprogram meddelandets detaljer till anpassningsmodulen och får tillbaka ett anpassat meddelande, svaret ”inte intresserad” eller instruktionen ”blockera detta meddelande nu!”. Dessa utbyten omfattar ofta meddelandekroppar.']]}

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
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
