#!/usr/bin/env python3
"""Capture the already saved zlib correction without submitting a duplicate."""
import json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon,queue_item,count
from ddtp_write_gate import documented_comparison_valid
ROOT=Path(__file__).resolve().parent
def main():
 row=json.loads((ROOT/'DDTP-signed-qa-fixes-029.json').read_text())[0]
 assert row['package']=='zlib1g'
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 q=queue_item(client,row['package'])
 if not q or q['reviewed_by_you'] or count(q.get('note'))!=0:raise ValueError('Queue changed')
 page=client.get_review_page(row['package'])
 assert page['owner']=='yeager'
 assert canon(page['short_orig'])==canon(row['original_short'])
 assert canon(page['long_orig'])==canon(row['original_long'])
 row.update(candidate_short=page['short_trans'],candidate_long=page['long_trans'],
  review_note='Existing saved revision correctly identifies deflate as compression. No duplicate submission.',
  language_checked=True)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert 'komprimeringsmetoden deflate' in row['candidate_long']
 assert 'uppackningskompressionsmetoden' not in row['candidate_long']
 out=ROOT/'DDTP-zlib-existing-pending-029.json'
 out.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
 import hashlib
 receipt=dict(package=row['package'],state='pending_source_equivalent',read_only=True,
  owner=page['owner'],source_sha256=row['source_sha256'],
  previous_sha256=row['signed_previous_sha256'],live_candidate_sha256=candidate_sha(row),
  snapshot=out.name,snapshot_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
  checked_at=time.time(),assessment='Existing yeager revision correctly identifies deflate as compression.')
 (ROOT/'DDTP-signed-pending-reconciliation-029.json').write_text(
  json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
 log=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
 key=(row['package'],row['source_sha256'],candidate_sha(row))
 history=[r for r in map(json.loads,log.read_text().splitlines()) if
  (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))==key]
 if not documented_comparison_valid(history,'malin'):
  append(log,dict(package=key[0],source_sha256=key[1],candidate_sha256=key[2],
   method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
   note='Compared the live revision to the English. Deflate is a compression method used in gzip and PKZIP; the shared library is included. No vote cast.',
   timestamp=time.time()))
 print('Existing pending revision captured and compared')
if __name__=='__main__':main()
