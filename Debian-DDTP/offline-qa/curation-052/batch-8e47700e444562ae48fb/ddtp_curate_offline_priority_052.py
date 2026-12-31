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

TEXT = {
 'python3-pip': ('Installationsprogram för Python-paket', [
  'pip är installationsprogrammet för Python-paket. Det fungerar med virtualenv, gör inga partiella installationer, kan spara paketens tillstånd för att återskapa det, kan installera från andra källor än egg-paket och kan installera från versionshanteringsarkiv.',
  'Detta är Python 3-versionen av paketet.']),
 'libfile-sharedir-perl': ('Modul för att hitta andra filer än kodfiler vid körning', [
  'Syftet med File::ShareDir är att komplettera Class::Inspector och File::HomeDir. Dessa moduler gör en process som är välkänd bland erfarna Perl-utvecklare men som kan vara lite besvärlig mer tillgänglig för den bredare Perl-gemenskapen.']),
 'thunar-volman': ('Thunar-tillägg för volymhantering', [
  'Thunar Volume Manager är ett tillägg till filhanteraren Thunar som möjliggör automatisk hantering av flyttbara enheter och medier.']),
 'libkf6baloowidgets6': ('Gränssnittskomponenter för Baloo', [
  'Baloo är ett ramverk för att söka efter och hantera metadata.',
  'Detta paket innehåller grafiska gränssnittskomponenter för Baloo.']),
 'libkpim6akonadiagentbase6': ('Basbibliotek för Akonadi-agenter', [
  'Detta bibliotek innehåller klasser för att implementera agenter för Akonadis PIM-dataserver.',
  'Detta paket ingår i modulen med PIM-bibliotek för KDE:s utvecklingsplattform.']),
 'python-matplotlib-data': ('Pythonbaserat system för diagramritning (datapaket)', [
  'Matplotlib är ett renodlat Python-bibliotek för att skapa diagram av publiceringskvalitet i Python med en syntax som är bekant för Matlab-användare. Alla ritkommandon i pylab-gränssnittet kan nås antingen via ett funktionellt gränssnitt som Matlab-användare känner igen eller ett objektorienterat gränssnitt som Python-användare känner igen.',
  'Detta paket innehåller arkitekturoberoende data för python-matplotlib.']),
 'libkf6dav-data': ('Implementering av DAV-protokollet med KJobs – arkitekturoberoende filer', [
  'En implementering av DAV-protokollet med KJobs.',
  'Detta paket innehåller de arkitekturoberoende filer som behövs för att arbeta med KDav.',
  'Detta paket ingår i KDE Frameworks 6.']),
 'python3-cycler': ('Kombinerbar iterator för nyckelordsargument (Python 3)', [
  'När man använder matplotlib och ritar mer än en linje vill man ofta växla mellan en eller flera stilar för ritobjekten, men ritlogiken kan snabbt bli mycket komplicerad.',
  'För att lösa detta och göra det enkelt att växla mellan godtyckliga nyckelordsargument (kwargs) utvecklades klassen \x60Cycler\x60, en kombinerbar iterator för nyckelordsargument.',
  'Detta paket innehåller Python 3-versionen av Cycler.']),
 'libphonon4qt6-4t64': ('Multimediaramverk från KDE med Qt 6 – huvudbibliotek', [
  'Phonon är ett multimedia-API för Qt 6 som tillhandahåller ett uppgiftsorienterat abstraktionslager för att spela in, mixa, bearbeta och spela upp ljud och video.',
  'Detta paket innehåller huvudbiblioteket för Phonon, KDE:s plattformsoberoende multimediaramverk. Det krävs för att köra program som använder Phonon.']),
 'libakonadisearch-plugins': ('Akonadi-sökbibliotek – insticksmoduler för körning', [
  'Bibliotek som används för att söka i Akonadis PIM-dataserver.',
  'Detta paket innehåller insticksmoduler för körning.']),
 'python3-kiwisolver': ('Snabb implementering av Cassowarys begränsningslösare – Python 3.X', [
  'Kiwi är en effektiv C++-implementering av Cassowarys algoritm för att lösa begränsningar. Implementeringen bygger på den ursprungliga artikeln om Cassowary. Den är *inte* en omarbetning av den ursprungliga C++-lösaren. Kiwi har utformats från grunden för att vara liten och snabb. Kiwi är 10 till 500 gånger snabbare än den ursprungliga Cassowary-lösaren, med en typisk förbättring på 40 gånger. Minnesbesparingen är genomgående större än en faktor 5.',
  'Utöver C++-lösaren levereras Kiwi med handskrivna Python-bindningar.',
  'Detta paket innehåller Python 3-versionen av kiwisolver.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY rank LIMIT 1", (name,)).fetchone()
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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
