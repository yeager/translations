#!/usr/bin/env python3
"""Read current pending alternatives without overwriting existing reviews."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent

def main():
 rows=json.loads((ROOT/'DDTP-signed-qa-fixes-016.json').read_text())
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Verified Yeager session required')
 out=[]
 for r in rows:
  time.sleep(8)
  try:
   p=client.get_review_page(r['package'])
   same=(canon(p['short_orig'])==canon(r['original_short'])
         and canon(p['long_orig'])==canon(r['original_long']))
   live=dict(r,candidate_short=p['short_trans'],candidate_long=p['long_trans'])
   exact=(canon(live['candidate_short'])==canon(r['candidate_short'])
          and canon(live['candidate_long'])==canon(r['candidate_long']))
   out.append(dict(package=r['package'],owner=p['owner'],source_matches=same,
     proposed_matches=exact,live_candidate_sha256=candidate_sha(live),
     live_short=p['short_trans'],live_long=p['long_trans'],
     structure_issues=structure_issues(r['original_long'],p['long_trans']) if same else [],
     checked_at=time.time()))
  except Exception as exc:
   out.append(dict(package=r['package'],error_type=type(exc).__name__,checked_at=time.time()))
  print(out[-1]['package'],out[-1].get('source_matches'),out[-1].get('proposed_matches'),out[-1].get('error_type'),flush=True)
 path=ROOT/'DDTP-signed-pending-audit-100.json'
 if path.exists():raise FileExistsError(path)
 path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
