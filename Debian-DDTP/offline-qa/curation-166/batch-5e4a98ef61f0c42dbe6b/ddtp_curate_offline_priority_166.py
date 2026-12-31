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
EXPECTED_SOURCE = {'gnome-themes-extra-data': '1f8bbc6a053d769dbcba55035eb04b4d16b0b9d4b4ef1ee768014815cd5fb9ca', 'kde-config-screenlocker': 'b9c484bcfd6e882b200dc933d8a0dd69000d19c116ac277251f8db35c4aa5cf8', 'libkf5kiontlm5': 'c4e1b9e4e84ab58a399f7f571922e881fbd468bd910803e46fb974783a354251', 'python3-cycler': '47bfb38265c39b259027598875d63316a8cd8b2917b0b6168a15162cbc6839cc'}  # gitleaks:allow - public source SHA256
TEXT = {'gnome-themes-extra-data': ['Adwaitas GTK 2-tema och Adwaita-darks GTK 3-tema – gemensamma filer', ['Detta paket innehåller de arkitekturoberoende gemensamma filerna för Adwaita, GNOMEs standardtema, för GTK 2. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.', 'Paketet gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat tema, Adwaita-dark. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att tillhandahålla både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOMEs inställningsprogram (gnome-control-center).']], 'kde-config-screenlocker': ['KCM-modul för kscreenlocker', ['KDE-modul för systeminställningar som konfigurerar kscreenlocker.', 'kscreenlocker kan konfigureras för att stödja PAM-systemet (Pluggable Authentication Modules) för lösenordskontroll när skärmen låses upp.', 'PAM är ett flexibelt, konfigurerbart system för användarautentisering som är transparent för program och finns på FreeBSD, Solaris och Linux (och kanske andra Unix-system).', 'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ Trots webbadressen är informationen inte specifik för Linux.', 'Detta paket innehåller KCM-inställningsmodulen för kscreenlocker.']], 'libkf5kiontlm5': ['abstraktion för resurs- och nätverksåtkomst (KIO:s NTLM-bibliotek)', ['KDE:s ramverk för in- och utmatning tillhandahåller ett enda API för att arbeta med filer, oavsett om de är lokala eller finns på en fjärrserver. Dessutom ger KIO Slaves stöd för enskilda protokoll. Några särskilt användbara är http, ftp, sftp, smb, nfs, ssh (fish), man, tar och zip.', 'Detta bibliotek implementerar autentiseringsprotokollet NTLM.']], 'python3-cycler': ['komponerbar iterator för nyckelordsargument (Python 3)', ['När man använder matplotlib och ritar flera linjer vill man ofta växla mellan en eller flera artiststilar, men plottningslogiken kan snabbt bli mycket invecklad.', 'För att lösa detta och göra det enkelt att växla mellan godtyckliga nyckelordsargument (kwargs) utvecklades klassen Cycler, en komponerbar iterator för nyckelordsargument.', 'Detta paket innehåller Python 3-versionen av Cycler.']]}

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
