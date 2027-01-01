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
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)['libtag2']
 s=r['source_sha256'];c=candidate_sha(r)
 assert s=='3dff33eba22e2560b7680573df15e487bad1dfcb64aa8004b8a07ab40590b555'
 assert c=='f44fed3c705e494697c0ab9ee0d4c31f6e57d06de0fd1c518186f294932fbabe'
 assert sha(r['original_short'],r['original_long'])==s
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a)
 if ('libtag2',s,c) not in previous:raise ValueError('Previous review unconfirmed')
 assert all(t in r['original_long'] and t in r['candidate_long'] for t in ('TagLib','MPL','LGPL'))
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='libtag2'),None)
 expected=1 if a=='axel' else 2
 if not q or q['reviewed_by_you'] or count(q['note'])!=expected:raise ValueError('Review count changed')
 p=client.get_review_page('libtag2')
 if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
  or canon(p['long_orig'])!=canon(r['original_long'])
  or canon(p['short_trans'])!=canon(r['candidate_short'])
  or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
 notes={
 'axel':'Compared TagLib API, listed formats and compatibility with the source.',
 'alma':'Checked extensibility, Unicode support, licensing and external dependencies.'}
 append(EVIDENCE,dict(account=a,package='libtag2',source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=notes[a]))
 print(a,'separate source comparison recorded',flush=True)
if __name__=='__main__':main()
