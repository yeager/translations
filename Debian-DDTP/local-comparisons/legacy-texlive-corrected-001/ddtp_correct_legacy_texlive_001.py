#!/usr/bin/env python3
"""Exact one-paragraph punctuation correction in signed 176-paragraph CTAN list."""
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX
from ddtp_bind_model_pending_review import digest
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_local_workbench import parts
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-legacy-independent-006.json'
OLD='vak – BibTeX-stil för ryska avhandlingar, böcker med mera'
NEW=OLD+'.'
def build():
 old=next(r for r in json.loads(SOURCE.read_text()) if r['package']=='texlive-bibtex-extra')
 original=old['candidate_long']
 if original.count(OLD)!=1:raise ValueError('vak paragraph changed')
 long=original.replace(OLD,NEW)
 before=parts(original);after=parts(long)
 diffs=[i for i,(a,b) in enumerate(zip(before,after)) if a!=b]
 if len(before)!=176 or len(after)!=176 or diffs!=[172] or structure_issues(old['original_long'],long):
  raise ValueError(f'Unexpected long description change: {diffs}')
 return dict(old,candidate_long=long,structured_candidate_long=long,
             structured_source_sha256=old['source_sha256'],
             structured_candidate_sha256=sha(old['candidate_short'],long),
             language_checked=True,second_pass_checked=False,advisory_only=True,
             signed_release_sha256=digest(INDEX/'InRelease'),
             previous_candidate_sha256=candidate_sha(old),
             provenance='exact one-paragraph punctuation correction; other 175 paragraphs unchanged')
if __name__=='__main__':
 out=ROOT/'DDTP-legacy-texlive-corrected-001.json'
 out.write_text(json.dumps([build()],ensure_ascii=False,indent=2)+'\n')
 print(out,1)
