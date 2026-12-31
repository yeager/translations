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
EXPECTED_SOURCE = {'kde-config-screenlocker': 'b9c484bcfd6e882b200dc933d8a0dd69000d19c116ac277251f8db35c4aa5cf8', 'python-matplotlib-data': 'f0a920a33198e872cb3f00aeb83fec0a37aff50fb661ed10a35b12037a1f086b', 'libkf6dav-data': '24fa7fbdcd2b1eaf93cdd6026f9ae0148078f2468e786d9253b7e8d35f336659', 'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc', 'libpackage-stash-perl': '16107e5603bb6074b0d33a67efe3c404aaa6836a655ad4b6d0a4843403f13e42', 'libqalculate-data': '93cf7320961b96006b67ba076b985352fff9ce381c4f0b91c587a304023ba50d', 'default-jre': '9f724e62324c30a28bbd1d18d7e3809ddb22009ab72cb728e8dd7f77479284b7'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'kde-config-screenlocker': ['KCM-modul för kscreenlocker', ['En modul för KDE:s systeminställningar som konfigurerar kscreenlocker.', 'kscreenlocker kan konfigureras för att stödja PAM (Pluggable Authentication Modules) för lösenordskontroll när skärmen låses upp.', 'PAM är ett flexibelt, konfigurerbart system för användarautentisering som är transparent för programmen och finns på FreeBSD, Solaris och Linux (och kanske andra Unix-system).', 'Information om PAM finns på dess hemsida:\nhttp://www.kernel.org/pub/linux/libs/pam/\n(Trots adressen är informationen inte specifik för Linux.)', 'Detta paket innehåller KCM-inställningsmodulen för kscreenlocker.']], 'python-matplotlib-data': ['Pythonbaserat plottningssystem (datapaket)', ['Matplotlib är ett renodlat Python-bibliotek som är utformat för att skapa diagram av publiceringskvalitet i Python med en syntax som är bekant för Matlab-användare. Alla plottningskommandon i pylab-gränssnittet kan nås antingen via ett funktionellt gränssnitt som är bekant för Matlab-användare eller ett objektorienterat gränssnitt som är bekant för Python-användare.', 'Detta paket innehåller arkitekturoberoende data för python-matplotlib.']], 'libkf6dav-data': ['DAV-protokollimplementation med KJobs – arkitekturoberoende filer', ['En implementation av DAV-protokollet med KJobs.', 'Detta paket innehåller de arkitekturoberoende filer som behövs för KDav.', 'Detta paket ingår i KDE Frameworks 6.']], 'python3-cycler': ['Sammansättningsbar iterator för nyckelordsargument (Python 3)', ['När man använder matplotlib för att rita mer än en linje vill man ofta växla mellan en eller flera diagramstilar, men plottningslogiken kan snabbt bli mycket invecklad.', 'För att åtgärda detta och göra det enkelt att växla mellan godtyckliga ”kwargs” utvecklades klassen Cycler, en sammansättningsbar iterator för nyckelordsargument.', 'Detta paket innehåller Python 3-versionen av Cycler.']], 'libpackage-stash-perl': ['Modul med rutiner för hantering av symboltabeller', ['Package::Stash är en Perl-modul som tillhandahåller ett gränssnitt för att hantera stashes (Perls symboltabeller). Dessa operationer behövs ibland men blir ofta mycket röriga och är lätta att göra fel i.']], 'libqalculate-data': ['Kraftfull och lättanvänd skrivbordsräknare – data', ['Qalculate! är litet och enkelt att använda men har stor kraft och mångsidighet. Funktionerna omfattar anpassningsbara funktioner, enheter, godtycklig precision, plottning och ett grafiskt gränssnitt med en feltolerant inmatningsrad för uttryck (även om traditionella knappar kan användas som tillval).', 'Detta paket innehåller de datafiler som libqalculate behöver.']], 'default-jre': ['Standardkörmiljö för Java eller Java-kompatibel körmiljö', ['Detta beroendepaket pekar på den körmiljö för Java eller den Java-kompatibla körmiljö som rekommenderas för denna arkitektur, vilket är openjdk-25-jre för i386.']]}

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
