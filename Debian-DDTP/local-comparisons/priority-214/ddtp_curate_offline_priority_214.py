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
EXPECTED_SOURCE = {'libiterator-util-perl': '94572119a29dd3142f3b87ddae3ab7c2599818ed5fecea9e0da0075979c2ddd6', 'libmodplug1': 'a48d64d7543b463338012e0dc6bb09eb7b745fc055513ef6b1719af778db59ec', 'xfce4-screensaver': '0f6e61505140972db2076ba5b98e5eefad4cb9aaa8f68e08a5b2625c175dd0a1'}
TEXT = {'libiterator-util-perl': ['Användbara funktioner för att skapa och manipulera iteratorobjekt', ['Iterator::Util implementerar många användbara funktioner för att skapa och manipulera iteratorobjekt.', 'En "iterator" är ett objekt som representeras som ett kodblock som genererar "nästa värde" i en sekvens och som vanligtvis implementeras som en slutning. För mer information, inklusive en handledning om hur man använder iteratorobjekt, se dokumentationen om iteratorer.']], 'libmodplug1': ['delade bibliotek för MOD-musik baserade på ModPlug', ['Modulfiler (MOD-musik, tracker-musik) är en familj av musikfilformat som har sitt ursprung i MOD-filformatet på Amiga-system som användes i slutet av 1980-talet.', 'Det här är ett bibliotek baserat på koden för rendering av MOD-musik från ModPlug, en populär Windows-modspelare skriven av Olivier Lapicque, som finns på http://www.modplug.com.']], 'xfce4-screensaver': ['skärmsläckare och skärmlås integrerade med Xfce4-skrivbordet', ['Xfce Screensaver är en skärmsläckare med skärmlås som syftar till att ha enkla, förnuftiga och säkra standardinställningar och vara väl integrerad med Xfce-skrivbordet.', 'Det är en port av MATE Screensaver, som i sig är en port av GNOME Screensaver. Den har integrerats tätt med Xfce-skrivbordet och använder Xfce-bibliotek och konfigurationssystemet Xfconf.']]}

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
