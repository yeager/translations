#!/usr/bin/env python3
"""Route exact, already saved pending corrections to the normal Malin worker."""
import json,subprocess,sys
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha
from ddtp_popcon_rank import package_rank
ROOT=Path(__file__).resolve().parent
def main():
 pre=json.loads((ROOT/'DDTP-signed-fixes-035-live-preflight.json').read_text())
 _,rows=current_submitted_index(ROOT)
 selected=[]
 for p in pre:
  row=rows.get(p['package'])
  if (p.get('state')=='pending_different' and p.get('owner')=='yeager'
      and p.get('source_matches') and row
      and candidate_sha(row)==p.get('live_candidate_sha256')):
   selected.append(row)
 for row in sorted(selected,key=package_rank):
  print(row['package'],'targeted Malin review',flush=True)
  subprocess.run([sys.executable,'-u',str(ROOT/'ddtp_malin_model_worker.py'),
                  '--package',row['package'],'--limit','1'],check=True,cwd=ROOT)
if __name__=='__main__':main()
