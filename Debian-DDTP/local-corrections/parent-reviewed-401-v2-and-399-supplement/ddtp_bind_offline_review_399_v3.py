#!/usr/bin/env python3
"""Bind a separate local comparison to the exact 399 v3 revision."""
import hashlib,json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha,sha

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

batch=Path('offline-review-399-v3.json')
qa=Path('offline-review-399-v3-alla-granskningar.json')
review=Path('malin-independent-399-v3.json')
rows=json.loads(batch.read_text())
report=json.loads(review.read_text())
checks=json.loads(qa.read_text())
assert len(rows)==len(report['rows'])==len(checks['rows'])==1
assert report['batch_sha256']==checks['batch_sha256']==digest(batch)
assert report['qa_sha256']==digest(qa)
assert report['signed_source_verified'] and report['reviewer']=='separate-agent-malin-role'
r,f,q=rows[0],report['rows'][0],checks['rows'][0]
source,candidate=sha(r['original_short'],r['original_long']),candidate_sha(r)
assert r['package']==f['package']==q['package']=='texlive-metapost'
assert source==r['source_sha256']==f['source_sha256']==q['source_sha256']
assert candidate==f['candidate_sha256']==q['candidate_sha256']
assert f['verdict']=='equivalent' and q['all_five_reports_current']
assert not q['lint_errors'] and not q['lint_warnings']
bound=dict(batch=batch.name,batch_sha256=digest(batch),qa_sha256=digest(qa),
           signed_source_verified=True,reviewer=report['reviewer'],
           original_review=review.name,original_review_sha256=digest(review),
           scope='Local comparison only; no account review or publication claimed',
           rows=[dict(package=r['package'],source_sha256=source,candidate_sha256=candidate,
                      finding='semantically_equivalent',note=f['note'])])
Path('offline-review-399-v3-comparison.json').write_text(json.dumps(bound,ensure_ascii=False,indent=2)+'\n')
