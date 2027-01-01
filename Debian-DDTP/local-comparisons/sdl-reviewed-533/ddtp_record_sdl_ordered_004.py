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
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)['libsdl2-2.0-0']
 s=r['source_sha256'];c=candidate_sha(r)
 assert s=='86ea2ffaacb8c4c1cb3289a59abc18ffa468f78c21d8e081322b520157c0a5ee'
 assert c=='ead0c087c45e7c5132dcb067cccdb6b6e3b2dacc9ec398094ad1b70589a3b3f5'
 assert sha(r['original_short'],r['original_long'])==s
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a)
 if ('libsdl2-2.0-0',s,c) not in previous:raise ValueError('Previous review unconfirmed')
 assert all(t in r['original_long'] and t in r['candidate_long'] for t in ('SDL 2','SDL 3','sdl2-compat'))
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']=='libsdl2-2.0-0'),None)
 expected=1 if a=='axel' else 2
 if not q or q['reviewed_by_you'] or count(q['note'])!=expected:raise ValueError('Review count changed')
 p=client.get_review_page('libsdl2-2.0-0')
 if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(r['original_short'])
  or canon(p['long_orig'])!=canon(r['original_long'])
  or canon(p['short_trans'])!=canon(r['candidate_short'])
  or canon(p['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live text changed')
 notes={
 'axel':'Compared the SDL version compatibility, replacement library and advice to target SDL 3.',
 'alma':'Checked framebuffer, audio output, mouse and keyboard and the SDL 2 API supplied by sdl2-compat.'}
 append(EVIDENCE,dict(account=a,package='libsdl2-2.0-0',source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=notes[a]))
 print(a,'separate source comparison recorded',flush=True)
if __name__=='__main__':main()
