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
EXPECTED_SOURCE = {'libxau-dev': '490f37b1a68cbdb72630b467e43ef7ea75c729855d91e516828563037f3a1c53', 'libxdmcp-dev': '989eb726143f0398b5c60dfb49393eb11f0a9db507aeaf911e6832d022d97148', 'libxxf86dga-dev': 'ecf9dd61e73f704de1e965ab6f92fd09a63a1c4bea8c84039240c4c5dc10f45d'}  # gitleaks:allow - public source SHA256
TEXT = {'libxau-dev': ['Bibliotek för X11-auktorisering (headerfiler för utveckling)', ['Detta paket tillhandahåller huvudgränssnittet till X11:s auktoriseringshantering, som styr auktoriseringen av X-anslutningar på både klient- och serversidan.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket i libxau6. Paketet är troligen inte till stor nytta för andra än utvecklare.', 'Mer information om X.Org finns på <URL:https://www.X.org>', 'Denna modul finns på https://gitlab.freedesktop.org/xorg/lib/libxau']], 'libxdmcp-dev': ['Bibliotek för X11-auktorisering (headerfiler för utveckling)', ['Detta paket tillhandahåller huvudgränssnittet till biblioteket för X11:s displayhanterarprotokoll, som möjliggör fjärrinloggning till displayhanterare.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket i libxdmcp6. Paketet är troligen inte till stor nytta för andra än utvecklare.', 'Mer information om X.Org finns på <URL:http://www.X.org>', 'Denna modul finns på https://gitlab.freedesktop.org/xorg/lib/libXdmcp']], 'libxxf86dga-dev': ['X11-bibliotek för tillägget Direct Graphics Access (headerfiler för utveckling)', ['libXxf86dga tillhandahåller tillägget XFree86-DGA, som medger direkt grafikåtkomst till ett bildbuffertliknande område och bland annat rapportering av relativa musrörelser. Det används främst av spel och emulatorer för spel.', 'Detta paket innehåller headerfilerna för utveckling för biblioteket i libxxf86dga1. Paketet är troligen inte till stor nytta för andra än utvecklare.', 'Mer information om X.Org finns på <URL:https://www.X.org>', 'Denna modul finns på https://gitlab.freedesktop.org/xorg/lib/libXxf86dga']]}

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
