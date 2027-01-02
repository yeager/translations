#!/usr/bin/env python3
"""Bind Malin's separate local comparison to the exact email-simple revision."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

batch = Path('offline-review-email-simple-396.json')
qa = Path('offline-review-email-simple-396-alla-granskningar.json')
review = Path('malin-independent-email-simple-396.json')
rows = json.loads(batch.read_text())
report = json.loads(review.read_text())
checks = json.loads(qa.read_text())
assert len(rows) == len(report['rows']) == len(checks['rows']) == 1
assert report['batch_sha256'] == checks['batch_sha256'] == digest(batch)
assert report['qa_sha256'] == digest(qa)
assert report['signed_source_verified'] and report['reviewer'] == 'separate-agent-malin-role'
r, finding, q = rows[0], report['rows'][0], checks['rows'][0]
source, candidate = sha(r['original_short'], r['original_long']), candidate_sha(r)
assert r['package'] == finding['package'] == q['package'] == 'libemail-simple-perl'
assert source == r['source_sha256'] == finding['source_sha256'] == q['source_sha256']
assert candidate == finding['candidate_sha256'] == q['candidate_sha256']
assert finding['verdict'] == 'equivalent'
assert q['all_five_reports_current'] and not q['lint_errors'] and not q['lint_warnings']
bound = dict(batch=batch.name, batch_sha256=digest(batch), qa_sha256=digest(qa),
             signed_source_verified=True, reviewer=report['reviewer'],
             original_review=review.name, original_review_sha256=digest(review),
             scope='Local comparison only; no account review or publication claimed',
             rows=[dict(package=r['package'], source_sha256=source,
                        candidate_sha256=candidate, finding='semantically_equivalent',
                        note=finding['note'])])
Path('offline-review-email-simple-396-comparison.json').write_text(
    json.dumps(bound, ensure_ascii=False, indent=2)+'\n')
