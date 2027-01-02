#!/usr/bin/env python3
"""Attach exact hash-bound local evidence to existing unstaged drafts."""
import argparse
import hashlib
import json
from pathlib import Path
from ddtp_import_compared_drafts import ROOT, local_evidence
from ddtp_queue_correct_worker import candidate_sha
from ddtp_current_description_index import package_index


def adopt(db, batch, report, root=ROOT):
    rows = json.loads(batch.read_text())
    report_hash = hashlib.sha256(report.read_bytes()).hexdigest()
    current = package_index()
    count = 0
    for row in rows:
        name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
        if row.get('description_md5') not in current.get(name, set()):
            continue
        existing = db.execute("""SELECT item,evidence FROM jobs WHERE package=?
            AND source=? AND candidate=? AND status='assistant_compared'""",
            (name, source, candidate)).fetchone()
        if not existing:
            continue
        item, old = json.loads(existing[0]), json.loads(existing[1] or '{}')
        if (old.get('existing_translation_check') or old.get('promotion_hold')
                or old.get('separate_local_comparison')):
            continue
        item.update(local_comparison_report=report.name, local_comparison_sha256=report_hash)
        evidence = local_evidence(item, source, candidate, root)
        if not evidence:
            continue
        evidence['previous_local_evidence'] = old
        with db:
            count += db.execute("""UPDATE jobs SET item=?,evidence=?,retry=0 WHERE
                package=? AND source=? AND candidate=? AND status='assistant_compared'
                AND evidence IS ?""", (json.dumps(item,ensure_ascii=False),
                json.dumps(evidence,ensure_ascii=False), name,source,candidate,existing[1])).rowcount
    return count


if __name__ == '__main__':
    from ddtp_offline_review import connect
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch',type=Path)
    parser.add_argument('report',type=Path)
    args=parser.parse_args()
    print('Adopted',adopt(connect(),args.batch,args.report),'local comparisons')
