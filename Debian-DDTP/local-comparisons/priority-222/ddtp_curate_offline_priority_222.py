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
EXPECTED_SOURCE = {'kde-config-screenlocker': 'b9c484bcfd6e882b200dc933d8a0dd69000d19c116ac277251f8db35c4aa5cf8', 'gimp-data': 'f20dddf8015e11f8c3e55e84b2fcf7dbda632c3fad3b84f7d350615442fa2ffe', 'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc', 'libpackage-stash-perl': '16107e5603bb6074b0d33a67efe3c404aaa6836a655ad4b6d0a4843403f13e42', 'tcl8.6': '9ffc25ff54313c48031ad1837185301dc092d64e83ae587115c90505a9cf9e59', 'wireshark-common': '157ca86a08f91862715bc9580b83908b68d464f2e73f39d10841a164dfe87e36'}
TEXT = {'kde-config-screenlocker': ['KCM-modul för kscreenlocker', ['KDE-systeminställningsmodul för att konfigurera kscreenlocker.', 'kscreenlocker kan konfigureras för att använda PAM-systemet (Pluggable Authentication Modules) för lösenordskontroll när skärmen låses upp.', 'PAM är ett flexibelt, konfigurerbart system för användarautentisering som är transparent för program och finns på FreeBSD, Solaris och Linux (och kanske andra Unix-system).', 'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ (trots webbadressen är informationen inte specifik för Linux).', 'Detta paket innehåller KCM-inställningsmodulen för kscreenlocker.']], 'gimp-data': ['Datafiler för GIMP', ['Detta paket innehåller arkitekturoberoende stödfiler för användning med GIMP.']], 'python3-cycler': ['Komponerbar iterator för nyckelordsargument (Python 3)', ['När man använder matplotlib och ritar flera linjer vill man ofta växla mellan en eller flera stilar för ritobjekt, men logiken för uppritningen kan snabbt bli mycket invecklad.', 'För att lösa detta och göra det enkelt att växla mellan godtyckliga nyckelordsargument (kwargs) utvecklades klassen Cycler, en komponerbar iterator för nyckelordsargument.', 'Detta paket innehåller Python 3-versionen av Cycler.']], 'libpackage-stash-perl': ['Modul med rutiner för att hantera symboltabeller', ['Package::Stash är en Perl-modul som tillhandahåller ett gränssnitt för att hantera symboltabeller (stashes i Perl). Dessa operationer behövs ibland, men är ofta besvärliga och lätta att göra fel i.']], 'tcl8.6': ['Tcl (the Tool Command Language) v8.6 – skal', ['Tcl är ett kraftfullt, lättanvänt, inbäddningsbart och plattformsoberoende tolkat skriptspråk. Detta paket innehåller Tcl-skalet som behövs för att köra Tcl-skript. Denna version har trådstöd.']], 'wireshark-common': ['Nätverkstrafikanalysator – gemensamma filer', ['Wireshark är en nätverkssniffer, ett verktyg som fångar upp och analyserar paket från nätverket. Wireshark kan avkoda för många protokoll för att de ska kunna räknas upp här.', 'Detta paket tillhandahåller filer som är gemensamma för både wireshark och tshark (konsolversionen).']]}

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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
