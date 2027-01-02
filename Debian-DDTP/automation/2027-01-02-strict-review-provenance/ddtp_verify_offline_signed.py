#!/usr/bin/env python3
"""Verify explicitly scoped, independently compared signed drafts locally. Never submits or votes."""
import hashlib
import json
import re
from pathlib import Path

from ddtp_queue_correct_worker import candidate_sha, sha

TOOLS = ('svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def author_report_name(stage, serial):
    """Choose the unique author report bound to the current batch and QA."""
    stage = Path(stage)
    stem = 'DDTP-signed-qa-fixes-' + serial
    batch_hash = digest((stage / (stem + '.json')).read_bytes())
    qa_hash = digest((stage / (stem + '-alla-granskningar.json')).read_bytes())
    paths = [stage / f'malin-author-comparison-{serial}.json']
    paths.extend(stage.glob(f'malin-author-comparison-{serial}-v[0-9]*.json'))
    paths.append(stage / f'author-semantic-signed-{serial}.json')
    matches = []
    for path in paths:
        if not path.exists():
            continue
        report = json.loads(path.read_bytes())
        if report.get('batch_sha256') == batch_hash and report.get('qa_sha256') == qa_hash:
            matches.append(path.name)
    if len(matches) != 1:
        raise ValueError('Expected one current author comparison')
    return matches[0]


def verify_author(author, row):
    """Keep author comparison provenance distinct from independent review."""
    if author.get('reviewer') == 'author-malin-role':
        if (len(author.get('rows', [])) != 1
            or author['rows'][0].get('previous_sha256') != row.get('signed_previous_sha256')):
            raise ValueError('Author predecessor differs')
        return
    if (author.get('reviewer') != 'assistant-author-semantic-review'
        or author.get('scope') != 'local draft only; not independent review or DDTSS action'
        or author.get('signed_source_verified') is not True
        or len(author.get('rows', [])) != 1):
        raise ValueError('Unsupported author provenance')
    result = author['rows'][0]
    if (result.get('verdict') != 'author_compared'
        or result.get('description_md5') != row['description_md5']
        or result.get('release_sha256') != row['release_sha256']):
        raise ValueError('Author comparison identity differs')
    split = lambda s: re.split(r'\n[ \t]*\.[ \t]*\n', s.strip())
    source_parts, target_parts = split(row['original_long']), split(row['candidate_long'])
    if len(source_parts) != len(target_parts):
        raise ValueError('Author segment coverage differs')
    expected = ['short'] + [f'paragraph-{i}' for i in range(1, len(source_parts) + 1)]
    segments = result.get('segments', [])
    if ([s.get('field') for s in segments] != expected
        or any(not isinstance(s.get('note'), str) or not s['note'].strip() for s in segments)):
        raise ValueError('Incomplete author segment evidence')


def verify(stage, signed_pairs, release_sha, linter_revision, serial=None):
    """Check exact local evidence against the current verified signed index."""
    stage = Path(stage)
    serial = serial or stage.name.removeprefix('staged-')
    if not re.fullmatch(r'\d{3}', serial) or int(serial) < 580:
        raise ValueError('Unrecognized independently reviewed batch')
    stem = 'DDTP-signed-qa-fixes-' + serial
    batch = (stage / (stem + '.json')).read_bytes()
    qa_raw = (stage / (stem + '-alla-granskningar.json')).read_bytes()
    author = json.loads((stage / author_report_name(stage, serial)).read_bytes())
    independent = stage / ('offline-review-signed-' + serial + '.json')
    if independent.exists():
        proof = json.loads(independent.read_bytes())
        expected_reviewer = 'separate-agent-offline-review-role'
    else:
        proof = json.loads((stage / ('malin-independent-signed-' + serial + '.json')).read_bytes())
        expected_reviewer = 'separate-agent-malin-role'
    pred = json.loads((stage / ('signed-predecessor-proof-' + serial + '.json')).read_bytes())
    rows, qa = json.loads(batch), json.loads(qa_raw)
    if len(rows) != 1 or len(qa.get('rows', [])) != 1 or len(proof.get('rows', [])) != 1:
        raise ValueError('Expected exactly one reviewed row')
    row, check, review = rows[0], qa['rows'][0], proof['rows'][0]
    source, candidate = row['source_sha256'], candidate_sha(row)
    old = signed_pairs[row['description_md5']]
    if (sha(row['original_short'], row['original_long']) != source
        or row.get('release_sha256') != release_sha
        or old['package'] != row['package']
        or sha(old['original_short'], old['original_long']) != source
        or candidate_sha(old) != row['signed_previous_sha256']
        or any(pred.get(k) != row.get(k) for k in
               ('package', 'description_md5', 'source_sha256', 'release_sha256',
                'signed_previous_sha256', 'signed_inventory', 'signed_inventory_sha256'))):
        raise ValueError('Signed source or predecessor differs')
    for report in (author, proof):
        if (report.get('batch_sha256') != digest(batch) or report.get('qa_sha256') != digest(qa_raw)
            or len(report.get('rows', [])) != 1):
            raise ValueError('Stale comparison evidence')
    verify_author(author, row)
    if (proof.get('reviewer') != expected_reviewer
        or proof.get('scope') != 'local only; no DDTSS action'
        or proof.get('signed_source_verified') is not True
        or review.get('verdict') != 'equivalent' or not review.get('note')):
        raise ValueError('Independent local role or verdict missing')
    for result in (check, review, author['rows'][0]):
        if result.get('package') != row['package'] or result.get('source_sha256') != source or result.get('candidate_sha256') != candidate:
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
