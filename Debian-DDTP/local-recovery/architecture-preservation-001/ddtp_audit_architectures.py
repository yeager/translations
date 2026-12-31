#!/usr/bin/env python3
"""Read-only architecture identifier audit of the offline DDTP queue."""
import argparse
import json
import sqlite3
from pathlib import Path
from ddtp_structure_gate import architecture_issues

def audit(database):
    db = sqlite3.connect(Path(database).resolve().as_uri() + '?mode=ro', uri=True)
    counts, flags = {}, []
    try:
        for package, status, source, candidate, raw in db.execute(
            "SELECT package,status,source,candidate,item FROM jobs WHERE status IN "
            "('assistant_compared','local_compared','staged','model_pending','needs_check','qa_pending')"
        ):
            item = json.loads(raw)
            fields = ('original_short', 'original_long', 'candidate_short', 'candidate_long')
            counts.setdefault(status, {'checked': 0, 'missing': 0})
            if not all(k in item for k in fields):
                counts[status]['missing'] += 1
                continue
            counts[status]['checked'] += 1
            issues = architecture_issues(item['original_short'] + '\n' + item['original_long'],
                                         item['candidate_short'] + '\n' + item['candidate_long'])
            if issues:
                flags.append(dict(package=package, status=status, source_sha256=source,
                                  candidate_sha256=candidate, issues=issues))
    finally:
        db.close()
    return dict(counts=counts, flags=flags, semantic_review=False)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('database')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = json.dumps(audit(args.database), ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(result)
    else:
        print(result, end='')
