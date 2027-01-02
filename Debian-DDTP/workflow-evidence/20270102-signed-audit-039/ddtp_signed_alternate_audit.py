#!/usr/bin/env python3
"""Audit signed alternatives to ordered live revisions without claiming exact publication."""
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_manual_signed_tmx import verified_comparisons
from ddtp_queue_correct_worker import candidate_sha
from ddtp_signed_published_sources import signed_pairs
from ddtp_signed_semantic_worker import history, LOG
from ddtp_verify_signed_publications import saved_rows, text_key

ROOT = Path(__file__).resolve().parent


def evidence_status(source, candidate, manual, model):
    key = source, candidate
    if key in manual:
        return 'assistant_compared'
    entries = model.get(key, [])
    if not entries:
        return 'unreviewed'
    latest = max(entries, key=lambda x: x.get('timestamp', 0))
    return {'equivalent': 'model_equivalent', 'needs_check': 'needs_check',
            'error': 'model_error'}.get(latest.get('status'), 'unreviewed')


def audit(signed_report, ordered_keys, rows, pairs, manual, model):
    results = []
    for r in signed_report['rows']:
        key = tuple(r.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))
        if r['status'] != 'signed_other_translation' or key not in ordered_keys:
            continue
        base = dict(package=key[0], live_source_sha256=key[1], live_candidate_sha256=key[2],
                    description_md5=r['description_md5'])
        live = rows.get(key)
        alternatives = []
        for md5 in r['description_md5']:
            signed = pairs.get(md5)
            if not live or not signed:
                continue
            if text_key(live['original_short'], live['original_long']) != text_key(
                    signed['original_short'], signed['original_long']):
                continue
            if text_key(live['candidate_short'], live['candidate_long']) == text_key(
                    signed['candidate_short'], signed['candidate_long']):
                continue
            source, candidate = signed['source_sha256'], candidate_sha(signed)
            alternatives.append(dict(description_md5=md5, source_sha256=source,
                candidate_sha256=candidate, review=evidence_status(source, candidate, manual, model)))
        results.append(dict(base, signed_alternatives=alternatives,
                            status='different_signed_text' if alternatives else 'source_or_text_unverified',
                            exact_publication=False))
    return results


def main():
    report = json.loads((ROOT/'DDTP-signed-exact-publication.json').read_text())
    ordered = json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
    keys = {tuple(k) for k in ordered.get('verified_keys', [])
            if isinstance(k, list) and len(k) == 3}
    manual = {(row['source_sha256'], proof['candidate_sha256'])
              for row, proof in verified_comparisons(ROOT)}
    model = defaultdict(list)
    for key, entry in history(LOG).items():
        model[key[2:]].append(entry)
    results = audit(report, keys, saved_rows(ROOT, include_observed=True), signed_pairs(), manual, model)
    counts = Counter(a['review'] for r in results for a in r['signed_alternatives'])
    output = dict(checked_at=time.time(), release_sha256=report['release_sha256'],
                  scope='Ordered live revisions with different signed Swedish text',
                  exact_publications=0, review_evidence_counts=dict(counts), rows=results,
                  note='Model or assistant comparisons are advisory. Different signed text does not prove publication of the live revision.')
    write_json(ROOT/'DDTP-signed-alternate-audit.json', output)
    print('Signed alternatives', len(results), dict(counts), flush=True)


if __name__ == '__main__':
    main()
