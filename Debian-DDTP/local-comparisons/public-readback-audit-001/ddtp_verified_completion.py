#!/usr/bin/env python3
"""Audit exact signed Swedish revisions against ordered DDTSS account receipts."""
import hashlib
import json
from pathlib import Path

from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
ACCOUNTS = ('malin', 'axel', 'alma')
METHODS = {'assistant_source_check', 'separate_assistant_language_pass',
           'exact_reviewed_translation_memory', 'assistant_live_source_comparison',
           'assistant_separate_source_review', 'assistant_additional_source_review',
           'local_model_source_comparison', 'self_attested_human'}


def identity(row):
    return tuple(row.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))


def receipts(root):
    paths = set(root.glob('DDTP-assistent-*-reviews-*.jsonl'))
    paths.update(root / name for name in ('DDTP-assistant-source-checks.jsonl',
                                         'DDTP-separate-malin-reviews.jsonl',
                                         'DDTP-documented-malin-reviews.jsonl',
                                         'DDTP-additional-reviews.jsonl',
                                         'DDTP-live-observed-reviews.jsonl',
                                         'DDTP-attested-live-reviews.jsonl',
                                         'DDTP-published-038-additional.jsonl',
                                         'DDTP-office-followup-reviews.jsonl'))
    comparisons = {}
    comparison_log = root / 'DDTP-postsave-malin-assistant-checks.jsonl'
    if comparison_log.exists():
        for line in comparison_log.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if (r.get('method') in ('assistant_manual_source_comparison', 'local_model_source_comparison')
                    and r.get('account_session') == 'malin'):
                comparisons.setdefault(identity(r), []).append(r)
    for path in sorted(paths):
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
                if path.name == 'DDTP-documented-malin-reviews.jsonl':
                    matches = [r for r in comparisons.get(identity(row), [])
                               if r.get('timestamp', float('inf')) <= row.get('timestamp', 0)]
                    method = ('local_model_source_comparison'
                              if row.get('review_method') == 'local_model_source_comparison'
                              else 'assistant_manual_source_comparison')
                    latest = max((r for r in matches if r.get('method') == method),
                                 key=lambda r: r['timestamp'], default={})
                    expected = 'passed' if method == 'local_model_source_comparison' else 'equivalent'
                    if latest.get('status') != expected or not latest.get('note'):
                        continue
                    row = dict(row, review_note=latest['note'])
                yield row
            except ValueError:
                continue
    # The 038 follow-up journal records the original Malin receipt by phase.
    path = root / 'DDTP-published-038-followup.jsonl'
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if (row.get('phase') == 'review' and row.get('account') == 'malin'
                    and row.get('review_note') and row.get('status') in ('reviewed','published')):
                yield dict(row, review_method='assistant_separate_source_review')


def chain_for(key, rows, release_time, account_passes=None, require_account_pass=True,
              require_human_attestation=True):
    """Require three attributable, ordered advances for one exact revision."""
    if not all(key) or not isinstance(release_time, (int, float)):
        return None
    choices = {a: [] for a in ACCOUNTS}
    for r in rows:
        a = r.get('account')
        stamp = r.get('timestamp')
        before, after = r.get('review_count_before'), r.get('review_count_after')
        # Separate model calls and account names do not establish independent
        # human proofreading. Preserve those receipts for historical auditing.
        if require_human_attestation and (
                r.get('review_method') != 'self_attested_human' or not r.get('packet_sha256')):
            continue
        if (identity(r) != key or a not in choices or r.get('owner') != 'yeager'
            or r.get('review_method') not in METHODS or not (r.get('review_note') or r.get('note'))
            or r.get('verified_existing_review') or not isinstance(stamp, (int, float))
            or stamp > release_time or not isinstance(before, int)
            or before != ACCOUNTS.index(a)):
            continue
        if require_account_pass and a in ('axel', 'alma') and r.get('review_method') != 'self_attested_human':
            from ddtp_account_language_pass import account_pass
            if not account_pass(account_passes or {}, a, r, key[2], before=stamp):
                continue
        if a == 'alma':
            if r.get('status') != 'published' or not r.get('description_id'):
                continue
        elif r.get('status') != 'reviewed' or after != before + 1:
            continue
        choices[a].append(r)
    for m in choices['malin']:
        for a in choices['axel']:
            if m['timestamp'] > a['timestamp']:
                continue
            if not require_human_attestation and a.get('review_method') != 'self_attested_human':
                from ddtp_account_language_pass import account_pass
                check = account_pass(account_passes or {}, 'axel',
                                     dict(package=key[0], source_sha256=key[1]), key[2],
                                     before=a['timestamp'])
                if not check or check['compared_at'] < m['timestamp']:
                    continue
            for b in choices['alma']:
                if a['timestamp'] > b['timestamp']:
                    continue
                if not require_human_attestation and b.get('review_method') != 'self_attested_human':
                    from ddtp_account_language_pass import account_pass
                    check = account_pass(account_passes or {}, 'alma',
                                         dict(package=key[0], source_sha256=key[1]), key[2],
                                         before=b['timestamp'])
                    if not check or check['compared_at'] < a['timestamp']:
                        continue
                return (m, a, b)
    return None


def audit(signed_rows, review_rows, release_time, account_passes=None):
    by_key = {}
    for row in review_rows:
        by_key.setdefault(identity(row), []).append(row)
    exact = {identity(r) for r in signed_rows if r.get('status') == 'signed_exact'}
    human_chains, checked_after = set(), []
    for key in sorted(exact):
        if chain_for(key, by_key.get(key, []), release_time, account_passes):
            human_chains.add(key)
        elif chain_for(key, by_key.get(key, []), release_time, require_account_pass=False):
            from ddtp_account_language_pass import account_pass
            item = dict(package=key[0], source_sha256=key[1])
            if all(account_pass(account_passes or {}, a, item, key[2]) for a in ('axel', 'alma')):
                checked_after.append(key)
    assistant_chains = {key for key in exact
                        if chain_for(key, by_key.get(key, []), release_time, account_passes,
                                     require_human_attestation=False)}
    complete = [dict(zip(('package', 'source_sha256', 'candidate_sha256'), key))
                for key in sorted(assistant_chains)]
    complete_keys = {identity(row) for row in complete}
    descriptions = {md5 for row in signed_rows if identity(row) in complete_keys
                    and row.get('status') == 'signed_exact'
                    for md5 in (row.get('description_md5') or []) if isinstance(md5, str) and md5}
    ordered_descriptions = {md5 for row in signed_rows if identity(row) in assistant_chains
                            and row.get('status') == 'signed_exact'
                            for md5 in (row.get('description_md5') or [])
                            if isinstance(md5, str) and md5}
    after_keys = set(checked_after)
    after_descriptions = {md5 for row in signed_rows if identity(row) in after_keys
                          and row.get('status') == 'signed_exact'
                          for md5 in (row.get('description_md5') or []) if isinstance(md5, str) and md5}
    return dict(signed_exact_revisions=len(exact),
                signed_with_ordered_account_chain=len(assistant_chains),
                signed_with_ordered_unique_descriptions=len(ordered_descriptions),
                signed_with_three_account_chain=len(complete),
                signed_with_three_account_unique_descriptions=len(descriptions),
                signed_with_human_attested_chain=len(human_chains),
                signed_with_postpublication_checks=len(checked_after),
                postpublication_checked_unique_descriptions=len(after_descriptions-descriptions),
                signed_exact_missing_chain=len(exact)-len(assistant_chains), complete=complete)


def public_readback_counts(signed_rows, ordered_keys, readbacks, release_hash, release_time):
    """Count exact public readbacks for the same signed release and revision."""
    signed = {identity(r): set(r.get('description_md5') or [])
              for r in signed_rows if r.get('status') == 'signed_exact'}
    ordered = {identity(r) for r in ordered_keys}
    verified = {}
    for r in readbacks:
        key = identity(r)
        stamp = r.get('checked_at')
        if (key in ordered and key in signed and r.get('status') == 'exact_public'
            and r.get('release_sha256') == release_hash
            and set(r.get('description_md5') or []) & signed[key]
            and r.get('description_id') and isinstance(stamp, (int, float))
            and stamp >= release_time):
            verified[key] = signed[key] & set(r['description_md5'])
    return dict(signed_with_public_readback=len(verified),
                signed_with_public_readback_unique_descriptions=len(
                    {md for ids in verified.values() for md in ids}))


def main():
    signed = json.loads((ROOT / 'DDTP-signed-exact-publication.json').read_text())
    actual = hashlib.sha256((ROOT / '.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
    if signed['release_sha256'] != actual:
        raise SystemExit('Signed verification is stale; refresh it before auditing')
    coverage = json.loads((ROOT / 'ddtp_archive_coverage.json').read_text())
    if not coverage.get('release_timestamp'):
        raise SystemExit('Missing signed release timestamp')
    from ddtp_account_language_pass import load_passes
    result = audit(signed['rows'], receipts(ROOT), coverage['release_timestamp'], load_passes())
    readbacks = []
    for path in ROOT.glob('DDTP-postpublication-readbacks-*.jsonl'):
        readbacks.extend(json.loads(line) for line in path.read_text().splitlines() if line.strip())
    result.update(public_readback_counts(signed['rows'], result['complete'], readbacks,
                                         actual, coverage['release_timestamp']))
    result.update(release_sha256=actual, release_timestamp=coverage['release_timestamp'],
                  scope='exact saved revisions, signed Forky and ordered account receipts')
    write_json(ROOT / 'DDTP-verified-completion.json', result)
    print({k: v for k, v in result.items() if k != 'complete'})


if __name__ == '__main__':
    main()
