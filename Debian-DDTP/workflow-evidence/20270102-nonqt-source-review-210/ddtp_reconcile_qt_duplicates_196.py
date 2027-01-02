#!/usr/bin/env python3
"""Reconcile held Qt source variants with their separately staged replacements."""
import hashlib
import json
import time
from pathlib import Path

from ddtp_offline_review import SPOOL, connect
from ddtp_queue_review_corrected import canon
from ddtp_queue_correct_worker import sha, candidate_sha

ROOT = Path(__file__).resolve().parent
NAMES = ('libqt6svg6','libqt6opengl6','libqt6qml6','libqt6quick6',
         'libqt6qmlmodels6','libqt6qmlmeta6','libqt6sql6')
REPORTS = ('DDTP-qt-core-libraries-review-190', 'batch-874232f4ab4515c9f5bb',
           'batch-44d6897cb4fbb974d5bd')


def main():
    checks = {}
    for stem in REPORTS:
        batch = (SPOOL/(stem+'.json')).read_bytes()
        report = json.loads((SPOOL/(stem+'-alla-granskningar.json')).read_text())
        assert report['batch_sha256'] == hashlib.sha256(batch).hexdigest()
        for q in report['rows']:
            if q.get('all_five_reports_current') and not q.get('lint_errors'):
                checks[(q['package'],q['source_sha256'],q['candidate_sha256'])] = stem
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
            source,candidate,item = staged[0]
            report = checks.get((name,source,candidate))
            if not report:
                raise ValueError('Missing current QA: '+name)
            assert sha(item['original_short'],item['original_long']) == source
            assert candidate_sha(item) == candidate
            for old_source,old_candidate,status,raw,prior in records:
                if status != 'manual_required':
                    continue
                old = json.loads(raw)
                assert sha(old['original_short'],old['original_long']) == old_source
                assert candidate_sha(old) == old_candidate
                if (old['description_md5'] != item['description_md5']
                    or canon(old['original_short']) != canon(item['original_short'])
                    or canon(old['original_long']) != canon(item['original_long'])):
                    continue
                note = dict(package=name,old_source=old_source,old_candidate=old_candidate,
                            staged_source=source,staged_candidate=candidate,qa_report=report,
                            reason='Same signed description and canonical English; staged replacement retains live and separate review gates.',
                            checked_at=time.time())
                previous = json.loads(prior) if prior else {}
                previous['duplicate_reconciliation'] = note
                count = db.execute(
                    "UPDATE jobs SET status='superseded',evidence=? WHERE package=? AND source=? AND candidate=? AND status='manual_required'",
                    (json.dumps(previous,ensure_ascii=False),name,old_source,old_candidate)).rowcount
                if count != 1:
                    raise ValueError('Concurrent change: '+name)
                evidence.append(note)
    if evidence:
        with (ROOT/'DDTP-qt-duplicate-reconciliation-196.json').open('x') as out:
            json.dump(evidence,out,ensure_ascii=False,indent=2);out.write('\n')
    print(len(evidence),'redundant holds retired; staged jobs still require review')


if __name__ == '__main__':
    main()
