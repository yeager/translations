#!/usr/bin/env python3
"""Prepare a source-compared TagLib correction from the current live revision."""
import json,subprocess,sys
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_review_corrected import canon,count
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_send_parallel import validate
ROOT=Path(__file__).resolve().parent
def main():
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 c=dc.DDTSSClient('sv')
 if not c.is_logged_in('yeager'):raise RuntimeError('Owner session unavailable')
 n='python3-numpy-dev'
 q=next((x for x in c.get_package_statuses()['pending_review'] if x['package']==n),None)
 if not q or count(q['note'])!=0:raise ValueError('Not awaiting initial review')
 p=c.get_review_page(n)
 if p['owner']!='yeager':raise ValueError('Owner changed')
 _,rows=current_submitted_index(ROOT); old=rows[n]
 if canon(p['short_orig'])!=canon(old['original_short']) or canon(p['long_orig'])!=canon(old['original_long']):
  raise ValueError('Source changed')
 previous=sha(p['short_trans'],p['long_trans'])
 text=p['long_trans']
 assert 'huvudfiler för Python 3' in p['short_trans']
 old_text='Det här paketet installerar de huvudfiler som behövs för att bygga\n C/C++-tillägg med NumPy för Python 3.'
 assert old_text in text
 text=text.replace(old_text,'För att bygga C/C++-tillägg med NumPy för Python 3 behövs de headerfiler\n som paketet installerar.')

 row=dict(old,original_short=p['short_orig'],original_long=p['long_orig'],
  candidate_short=p['short_trans'].replace('huvudfiler för Python 3','headerfiler för Python 3'),candidate_long=text,previous_sha256=previous,
  source_sha256=sha(p['short_orig'],p['long_orig']),language_checked=True,advisory_only=True,
  review_note='Compared NumPy array, broadcasting, language integration and numerical capabilities. Clarified C/C++ header files using the established term headerfiler.')
 if requires_scope_review(row['original_short'],row['original_long']) or RISK.search(row['original_short']+' '+row['original_long']) or structure_issues(row['original_long'],text):raise ValueError('Scope or structure requires review')
 validate(row)
 batch=ROOT/'DDTP-codex-python3-numpy-dev-correction-014.json'
 with batch.open('x') as f:json.dump([row],f,ensure_ascii=False,indent=2);f.write('\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT)
if __name__=='__main__':main()
