#!/usr/bin/env python3
"""Document a separately inspected Noto revision after the preceding receipt."""
import argparse,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon,count
from ddtp_ordered_model_worker import read,previous_review_times,LOG
from ddtp_account_language_pass import EVIDENCE
ROOT=Path(__file__).resolve().parent
def main():
 ap=argparse.ArgumentParser();ap.add_argument('account',choices=['axel','alma']);a=ap.parse_args().account
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)['libkf5jobwidgets5']
 s=r['source_sha256'];c=candidate_sha(r)
 assert s=='3373eb88453a7a5856b6d4b1c94455ae187a7684b0221d8f5ee4a0341204eb2b'
 assert c=='c66acc1ef7836f18dfd64e11d1d9745313289a2107f42b66c81f55b47c9ff2c9'
 assert sha(r['original_short'],r['original_long'])==s
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a)
 if ('libkf5jobwidgets5',s,c) not in previous:raise ValueError('Previous review unconfirmed')
 assert 'KJob' in r['original_short'] and 'föräldrawidget' in r['candidate_long']
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='libkf5jobwidgets5'),None)
 expected=1 if a=='axel' else 2
 if not q or q['reviewed_by_you'] or count(q['note'])!=expected:raise ValueError('Review count changed')
 p=client.get_review_page('libkf5jobwidgets5')
 if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
  or canon(p['long_orig'])!=canon(r['original_long'])
  or canon(p['short_trans'])!=canon(r['candidate_short'])
  or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
 notes={
 'axel':'Compared KJob tracking and the parent widgets for error and progress dialogs.',
 'alma':'Checked rename/skip dialogs, the QWindow overload and timestamp handling.'}
 append(EVIDENCE,dict(account=a,package='libkf5jobwidgets5',source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=notes[a]))
 print(a,'separate source comparison recorded',flush=True)
if __name__=='__main__':main()
