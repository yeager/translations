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
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)['python3-reportbug']
 s=r['source_sha256'];c=candidate_sha(r)
 assert s=='d5d220761675086e16b30d008580044a8e689d773f873343a7a6e59f7f894fa8'
 assert c=='e151d0d29cb19aee30fcdb3015fed92c6f7a58807204a3139e7810d56df03792'
 assert sha(r['original_short'],r['original_long'])==s
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a)
 if ('python3-reportbug',s,c) not in previous:raise ValueError('Previous review unconfirmed')
 assert all(t in r['original_long'] and t in r['candidate_long'] for t in ('reportbug','Python','Debian'))
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='python3-reportbug'),None)
 expected=1 if a=='axel' else 2
 if not q or q['reviewed_by_you'] or count(q['note'])!=expected:raise ValueError('Review count changed')
 p=client.get_review_page('python3-reportbug')
 if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
  or canon(p['long_orig'])!=canon(r['original_long'])
  or canon(p['short_trans'])!=canon(r['candidate_short'])
  or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
 notes={
 'axel':'Compared the reporting purpose and Debian bug tracking integration.',
 'alma':'Checked the reusable Python modules and the instruction to install reportbug to report a bug.'}
 append(EVIDENCE,dict(account=a,package='python3-reportbug',source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=notes[a]))
 print(a,'separate source comparison recorded',flush=True)
if __name__=='__main__':main()
