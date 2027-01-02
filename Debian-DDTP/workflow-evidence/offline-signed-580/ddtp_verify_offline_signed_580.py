#!/usr/bin/env python3
"""Verify the independently compared Docker draft locally. Never submits or votes."""
import hashlib
import json
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha, sha

SOURCE = 'c8b8438dccc9271dd3aa99b30e55d474f3a78f13a765af82de6456de63dab00e'
CANDIDATE = '143a0b51905c03108de948ab26ad25a836329b71098d59ac48899b983954a20c'
TOOLS = ('svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify(stage, signed_pairs, release_sha, linter_revision):
    """Check exact local evidence against the current verified signed index."""
    stage = Path(stage)
    stem = 'DDTP-signed-qa-fixes-580'
    batch = (stage / (stem + '.json')).read_bytes()
    qa_raw = (stage / (stem + '-alla-granskningar.json')).read_bytes()
    author = json.loads((stage / 'malin-author-comparison-580.json').read_bytes())
    proof = json.loads((stage / 'offline-review-signed-580.json').read_bytes())
    pred = json.loads((stage / 'signed-predecessor-proof-580.json').read_bytes())
    rows, qa = json.loads(batch), json.loads(qa_raw)
    if len(rows) != 1 or len(qa.get('rows', [])) != 1 or len(proof.get('rows', [])) != 1:
        raise ValueError('Expected exactly one reviewed row')
    row, check, review = rows[0], qa['rows'][0], proof['rows'][0]
    old = signed_pairs[row['description_md5']]
    if (row['package'] != 'docker.io' or row['source_sha256'] != SOURCE
        or sha(row['original_short'], row['original_long']) != SOURCE
        or candidate_sha(row) != CANDIDATE
        or row.get('release_sha256') != release_sha
        or old['package'] != row['package']
        or sha(old['original_short'], old['original_long']) != SOURCE
        or candidate_sha(old) != row['signed_previous_sha256']
        or any(pred.get(k) != row.get(k) for k in
               ('package', 'description_md5', 'source_sha256', 'release_sha256',
                'signed_previous_sha256', 'signed_inventory', 'signed_inventory_sha256'))):
        raise ValueError('Signed source or predecessor differs')
    for report in (author, proof):
        if (report.get('batch_sha256') != digest(batch) or report.get('qa_sha256') != digest(qa_raw)
            or len(report.get('rows', [])) != 1):
            raise ValueError('Stale comparison evidence')
    if (author.get('reviewer') != 'author-malin-role'
        or proof.get('reviewer') != 'separate-agent-offline-review-role'
        or proof.get('scope') != 'local only; no DDTSS action'
        or proof.get('signed_source_verified') is not True
        or review.get('verdict') != 'equivalent' or not review.get('note')):
        raise ValueError('Independent local role or verdict missing')
    for result in (check, review, author['rows'][0]):
        if result.get('package') != row['package'] or result.get('source_sha256') != SOURCE or result.get('candidate_sha256') != CANDIDATE:
            raise ValueError('Comparison identity differs')
    if (qa.get('linter_revision') != linter_revision
        or qa.get('batch_sha256') != digest(batch) or qa.get('total') != 1
        or qa.get('all_five_reports_current') != 1 or qa.get('lint_errors') or qa.get('lint_warnings')
        or set(qa.get('tools', [])) != set(TOOLS) or not check.get('all_five_reports_current')
        or check.get('lint_errors') or check.get('lint_warnings')
        or not all(check.get('tools_current', {}).get(t) is True for t in TOOLS)):
        raise ValueError('Incomplete five-tool QA')
    return row


if __name__ == '__main__':
    from ddtp_signed_published_sources import signed_pairs
    from ddtp_build_debian_fallback import INDEX
    from ddtp_promote_signed_staging import current_revision
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', type=Path)
    args = parser.parse_args()
    row = verify(args.stage, signed_pairs(), digest((INDEX / 'InRelease').read_bytes()), current_revision())
    print('Verified locally:', row['package'])
