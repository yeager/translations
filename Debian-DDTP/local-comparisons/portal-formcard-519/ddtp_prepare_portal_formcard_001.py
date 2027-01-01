#!/usr/bin/env python3
"""Prepare two source-bound corrections for separate DDTP review."""
import json
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
STEM='DDTP-codex-portal-formcard-001'
def main():
 _,rows=current_submitted_index(ROOT)
 out=[]; proofs=[]
 changes={
  'libportal1': ('Bibliotek för Flatpak-portaler – del för användning utan grafiskt gränssnitt',
    ' som inte är specifik för grafiska gränssnitt (GUI).',
    ' utan krav på grafiskt gränssnitt (GUI).',
    'The final paragraph describes non-GUI-specific portal use; corrected agreement and clarified the distinction.'),
  'qml6-module-org-kde-kirigamiaddons-formcard': ('Formcard-modul för QML',
    'verktyg för formulärkort.', 'verktyg för formcard.',
    'Preserved the module identifier formcard; the source separately names treeview.'),
 }
 for name,(short,old,new,note) in changes.items():
  r=rows[name]
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  assert not requires_scope_review(r['original_short'],r['original_long'])
  assert not RISK.search(r['original_short']+' '+r['original_long'])
  assert old in r['candidate_long'] and r['candidate_long'].count(old)==1
  long=r['candidate_long'].replace(old,new)
  assert not structure_issues(r['original_long'],long)
  row=dict(r,action='changes',translation_sha256=candidate_sha(r),candidate_short=short,
   candidate_long=long,qa_note=note,language_checked=True,advisory_only=True)
  out.append(row)
  proofs.append(dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),
   previous_candidate_sha256=candidate_sha(r),method='local_assistant_source_comparison',note=note))
 data=(json.dumps(out,ensure_ascii=False,indent=2)+'\n').encode()
 for suffix in ['.json','-tool-input.json']:
  path=ROOT/(STEM+suffix)
  if path.exists(): raise FileExistsError(path)
  path.write_bytes(data)
 (ROOT/(STEM+'-evidence.json')).write_text(json.dumps(proofs,ensure_ascii=False,indent=2)+'\n')
 print('Prepared',len(out))
if __name__=='__main__':main()
