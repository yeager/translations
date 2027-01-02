#!/usr/bin/env python3
"""Retire redundant whitespace variants in favor of exact QA-bound staged jobs."""
import hashlib
import json
import time
from pathlib import Path

from ddtp_offline_review import SPOOL, connect
from ddtp_queue_review_corrected import canon
from ddtp_queue_correct_worker import sha, candidate_sha

ROOT = Path(__file__).resolve().parent
NAMES = ('libqt6network6', 'libqt6core6t64')
STEM = 'batch-874232f4ab4515c9f5bb'


def main():
    batch = (SPOOL/(STEM+'.json')).read_bytes()
    report = json.loads((SPOOL/(STEM+'-alla-granskningar.json')).read_text())
    assert report['batch_sha256'] == hashlib.sha256(batch).hexdigest()
    checks = {r['package']: r for r in report['rows']}
    db = connect()
    evidence = []
    with db:
        for name in NAMES:
            records = db.execute(
                'SELECT source,candidate,status,item,evidence FROM jobs WHERE package=?',
                (name,)).fetchall()
            staged = [(s,c,json.loads(i)) for s,c,t,i,e in records if t=='staged']
            if len(staged) != 1:
                raise ValueError('Expected one staged revision: '+name)
            source, candidate, item = staged[0]
            q = checks[name]
            assert sha(item['original_short'],item['original_long']) == source
            assert candidate_sha(item) == candidate
            assert q['source_sha256'] == source and q['candidate_sha256'] == candidate
            assert q['all_five_reports_current'] and not q['lint_errors']
            for old_source,old_candidate,status,raw,prior_evidence in records:
                if status not in ('needs_check','model_pending'):
                    continue
                old = json.loads(raw)
                assert sha(old['original_short'],old['original_long']) == old_source
                assert candidate_sha(old) == old_candidate
                if (old['description_md5'] != item['description_md5']
                    or canon(old['original_short']) != canon(item['original_short'])
                    or canon(old['original_long']) != canon(item['original_long'])):
                    continue
                note = dict(package=name,old_source=old_source,old_candidate=old_candidate,
                            staged_source=source,staged_candidate=candidate,
                            qa_report=STEM+'-alla-granskningar.json',
                            reason='Same description MD5 and canonical English; staged revision retains separate review.',
                            checked_at=time.time())
                previous = json.loads(prior_evidence) if prior_evidence else {}
                previous['duplicate_reconciliation'] = note
                count = db.execute(
                    "UPDATE jobs SET status='superseded',evidence=? WHERE package=? AND source=? AND candidate=? AND status=?",
                    (json.dumps(previous,ensure_ascii=False),name,old_source,old_candidate,status)).rowcount
                if count != 1:
                    raise ValueError('Concurrent change: '+name)
                evidence.append(note)
    if evidence:
        path = ROOT/'DDTP-qt-duplicate-reconciliation-195.json'
        with path.open('x') as out:
            json.dump(evidence,out,ensure_ascii=False,indent=2);out.write('\n')
    print(len(evidence),'redundant variants retired; staged reviews remain pending')


if __name__ == '__main__':
    main()
