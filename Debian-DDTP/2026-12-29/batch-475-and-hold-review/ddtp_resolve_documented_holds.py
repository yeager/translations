#!/usr/bin/env python3
"""Record explicit assistant source comparisons for the pinned reviewed revisions."""
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_queue_correct_worker import candidate_sha, sha, append
from ddtp_package_flags import blocked_revisions, flag

ROOT=Path(__file__).resolve().parent
NOTES=ROOT/'DDTP-assistant-hold-resolutions-001.json'
CHECKS=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def main():
    _,rows=current_submitted_index(ROOT)
    qualified=review_quality_rows(ROOT,rows)
    blocked=blocked_revisions()
    for note in json.loads(NOTES.read_text()):
        n=note['package']; row=qualified.get(n)
        key=(n,note['source_sha256'],note['candidate_sha256'])
        if (not row or key not in blocked or row['source_sha256']!=key[1]
            or sha(row['original_short'],row['original_long'])!=key[1]
            or candidate_sha(row)!=key[2] or not note.get('note')): continue
        append(CHECKS,dict(note,method='assistant_manual_source_comparison',
                           account_session='malin',status='equivalent',timestamp=time.time()))
        flag(n,'source_comparison_resolved',note['note'],key[1],key[2])
        print(n,'documented source comparison resolved hold',flush=True)
if __name__=='__main__':main()
