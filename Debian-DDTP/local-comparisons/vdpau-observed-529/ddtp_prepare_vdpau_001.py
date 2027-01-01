#!/usr/bin/env python3
"""Prepare a source-bound VDPAU terminology correction."""
import json
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
STEM='DDTP-codex-vdpau-001'
def main():
 _,rows=current_submitted_index(ROOT)
 r=rows['libvdpau1']
 assert sha(r['original_short'],r['original_long'])==r['source_sha256']
 assert not requires_scope_review(r['original_short'],r['original_long'])
 assert not RISK.search(r['original_short']+' '+r['original_long'])
 old='VDPAU:s skal- och spårningsbibliotek'
 assert r['candidate_long'].count(old)==1
 long=r['candidate_long'].replace(old,'VDPAU:s omslags- och spårningsbibliotek')
 assert not structure_issues(r['original_long'],long)
 note='Clarifies wrapper libraries as omslagsbibliotek and retains the separate tracing libraries.'
 row=dict(r,action='changes',translation_sha256=candidate_sha(r),candidate_long=long,
          qa_note=note,language_checked=True,advisory_only=True)
 data=(json.dumps([row],ensure_ascii=False,indent=2)+'\n').encode()
 for suffix in ('.json','-tool-input.json'):
  with (ROOT/(STEM+suffix)).open('xb') as f:f.write(data)
 proof=dict(package=r['package'],source_sha256=r['source_sha256'],
  candidate_sha256=candidate_sha(row),previous_candidate_sha256=candidate_sha(r),
  method='local_assistant_source_comparison',note=note)
 (ROOT/(STEM+'-evidence.json')).write_text(json.dumps([proof],ensure_ascii=False,indent=2)+'\n')
 print('Prepared',r['package'])
if __name__=='__main__':main()
