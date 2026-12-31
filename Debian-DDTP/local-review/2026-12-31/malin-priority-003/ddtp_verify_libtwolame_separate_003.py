#!/usr/bin/env python3
"""Read the saved revision through the authorized Malin session. Never vote."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha
ROOT=Path(__file__).resolve().parent
def main():
 rows=json.loads((ROOT/'DDTP-malin-priority-proposals-003.json').read_text())
 r=next(x for x in rows if x['package']=='libtwolame0')
 log=[json.loads(l) for l in (ROOT/'DDTP-malin-priority-owner-corrections-003.jsonl').read_text().splitlines()]
 assert any(x['package']==r['package'] and x['status']=='saved'
            and x['candidate_sha256']==r['candidate_sha256'] for x in log)
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Authorized session unavailable')
 queue={x['package'] for x in client.get_package_statuses()['pending_review']}
 if r['package'] not in queue:status='not_in_review_queue'
 else:
  time.sleep(10)
  p=client.get_review_page(r['package'])
  status=('exact_match' if p['owner']=='yeager'
   and sha(p['short_orig'],p['long_orig'])==r['source_sha256']
   and sha(p['short_trans'],p['long_trans'])==r['candidate_sha256'] else 'revision_changed')
 result=dict(package=r['package'],source_sha256=r['source_sha256'],
  candidate_sha256=r['candidate_sha256'],status=status,checked_at=time.time(),
  session='malin',method='read_only_source_comparison',
  note='The saved text preserves the MPEG layers, patent explanation, encoder history and shared library. No vote or human attestation.')
 (ROOT/'DDTP-libtwolame-separate-read-003.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(status,flush=True)
if __name__=='__main__':main()
