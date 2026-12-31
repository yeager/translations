#!/usr/bin/env python3
"""Record the assistant's source comparison after a separate Malin session read."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import append,candidate_sha,sha,dc
from ddtp_queue_review_corrected import canon
from ddtp_write_gate import documented_comparison_valid
ROOT=Path(__file__).resolve().parent
def main():
 row=json.loads((ROOT/'DDTP-signed-qa-fixes-031.json').read_text())[0]
 assert row['package']=='libapparmor1'
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 log=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
 key=(row['package'],row['source_sha256'],candidate_sha(row))
 history=[json.loads(l) for l in log.read_text().splitlines()]
 matches=[r for r in history if (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))==key]
 if documented_comparison_valid(matches,'malin'):return
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 page=client.get_review_page(row['package'])
 fields=(('short_orig','original_short'),('long_orig','original_long'),
         ('short_trans','candidate_short'),('long_trans','candidate_long'))
 assert page['owner']=='yeager' and all(canon(page[a])==canon(row[b]) for a,b in fields)
 note=('The source names the changehat AppArmor library. The Swedish short identifies '
       'changehat as profile switching. The long text preserves the shared library, '
       'linking programs, and switching profiles or hats. The local model returned '
       'incomplete segment coverage, so the assistant compared both fields directly. '
       'No approval vote was cast.')
 append(log,dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
  method='assistant_manual_source_comparison',account_session='malin',
  status='equivalent',note=note,timestamp=time.time()))
 print('Source comparison recorded')
if __name__=='__main__':main()
