#!/usr/bin/env python3
"""Stage the source-compared, currently live Yeager-owned Sratom revision."""
import json,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate,source_form_matches
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
ROOT=Path(__file__).resolve().parent

def main():
 capture=json.loads((ROOT/'.ddtp-sratom-live-capture.json').read_text())
 page=capture['page']
 assert capture['read_only'] and page['owner']=='yeager'
 assert time.time()-capture['checked_at']<3600
 row=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-547.json').read_text())
          if r['package']=='libsratom-0-0')
 assert source_form_matches(page['short_orig'],row['original_short'])
 assert source_form_matches(page['long_orig'],row['original_long'])
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 item=dict(row,candidate_short=page['short_trans'],candidate_long=page['long_trans'],
  checked_at=time.time(),review_note='Assistant compared the live Sratom text with the English source, including Turtle, Serd, Sord and network-transparent control.')
 assert candidate_sha(item)==capture['candidate_sha256']
 validate(item)
 assert not structure_issues(item['original_long'],item['candidate_long'])
 assert not issues(item) and not triage(item)['issues']
 out=ROOT/'DDTP-ranked-curated-sratom-live-091.json'
 if out.exists():raise FileExistsError(out)
 write_json(out,[item])
 print('Prepared exact live revision',candidate_sha(item))
if __name__=='__main__':main()
