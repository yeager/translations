#!/usr/bin/env python3
"""Resolve an incorrect Qt Declarative model objection by direct source comparison."""
import hashlib
import json
import time
from pathlib import Path

from ddtp_current_submitted_revisions import current_submitted_index, review_quality_rows
from ddtp_package_flags import blocked_revisions, flag
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
NAME = 'qml6-module-qtquick'
SOURCE = 'fb68e94ff2faee0146655fa383bc23c45e33705cd89396bf2f16869434c3aa91'
TARGET = '3315603d150746f8e63386cba14791fa9ce524639b8772bdab764e8de5ae0455'
NOTE = ('The source explicitly says the Qt Quick QML module for Qt Declarative. '
        'The Swedish preserves both names and the relationship. The generic '
        'cross-platform framework and widget description is also retained.')

def main():
 _, rows = current_submitted_index(ROOT)
 row = review_quality_rows(ROOT, rows)[NAME]
 assert sha(row['original_short'], row['original_long']) == SOURCE
 assert candidate_sha(row) == TARGET
 assert 'Qt Declarative' in row['original_long'] and 'Qt Declarative' in row['candidate_long']
 assert not requires_scope_review(row['original_short'], row['original_long'])
 assert not RISK.search(row['original_short']+' '+row['original_long'])
 assert not structure_issues(row['original_long'], row['candidate_long'])
 evidence = dict(package=NAME, source_sha256=SOURCE, candidate_sha256=TARGET,
                 method='assistant_source_comparison', note=NOTE,
                 account_approval=False, checked_at=time.time())
 path = ROOT/'DDTP-qtquick-source-adjudication-188.json'
 if not path.exists():
  with path.open('x') as out:
   json.dump(evidence,out,ensure_ascii=False,indent=2);out.write('\n')
 if (NAME,SOURCE,TARGET) in blocked_revisions():
  flag(NAME,'source_comparison_resolved',NOTE,SOURCE,TARGET)
 print(NAME,'source objection resolved; live approval remains unverified')

if __name__ == '__main__': main()
