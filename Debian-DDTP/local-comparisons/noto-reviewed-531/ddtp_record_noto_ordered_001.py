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
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)['fonts-noto-core']
 s=r['source_sha256'];c=candidate_sha(r)
 assert s=='e59d6272b582fb20a90b74cc68744ebf0b0fbc9e0fdb8c9da0538417003d57d0'
 assert c=='aab300a499f661eb14cf83904ff071455348e43e751bd3dd8e5a5ce11a522757'
 assert sha(r['original_short'],r['original_long'])==s
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a)
 if ('fonts-noto-core',s,c) not in previous:raise ValueError('Previous review unconfirmed')
 names=[[l.strip() for l in r[k].splitlines() if l.strip().startswith('* ')]
        for k in ('original_long','candidate_long')]
 assert names[0]==names[1] and len(names[0])==192
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='fonts-noto-core'),None)
 expected=1 if a=='axel' else 2
 if not q or q['reviewed_by_you'] or count(q['note'])!=expected:raise ValueError('Review count changed')
 p=client.get_review_page('fonts-noto-core')
 if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
  or canon(p['long_orig'])!=canon(r['original_long'])
  or canon(p['short_trans'])!=canon(r['candidate_short'])
  or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
 notes={
 'axel':'Compared the font family description and core weights, all 192 exact font names, and the fonts-noto-mono package dependency.',
 'alma':'Compared the complete font list and the explanation of No Tofu, the 103 scripts and U+FFFD replacement for unassigned or unknown characters.'}
 append(EVIDENCE,dict(account=a,package='fonts-noto-core',source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=notes[a]))
 print(a,'separate source comparison recorded',flush=True)
if __name__=='__main__':main()
