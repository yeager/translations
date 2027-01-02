#!/usr/bin/env python3
"""Paced read-only public DDTP reconciliation for Popcon-priority signed variants."""
import argparse
import hashlib
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, verify_indexes
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_signed_published_sources import signed_pairs
from ddtp_terminal_public_readback import parse_page
from ddtp_verify_signed_publications import saved_rows, text_key

ROOT = Path(__file__).resolve().parent
TRIAGE = ROOT / 'DDTP-signed-other-priority-triage-001.json'
OUTPUT = ROOT / 'DDTP-signed-other-top20-live-reconciliation-001.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def classify(public_source, public_swedish, older, signed):
    if text_key(*public_source) != text_key(older['original_short'], older['original_long']):
        return 'source_differs'
    if (public_swedish is None or not public_swedish[0].strip()
        or 'not translated' in public_swedish[1]
        or '<trans>' in public_swedish[1]):
        return 'missing_swedish'
    old_match = text_key(*public_swedish) == text_key(older['candidate_short'], older['candidate_long'])
    signed_match = text_key(*public_swedish) == text_key(signed['candidate_short'], signed['candidate_long'])
    if old_match and signed_match:
        return 'both_texts_equivalent'
    if old_match:
        return 'older_chain_exact'
    if signed_match:
        return 'public_matches_signed_text'
    return 'third_text'


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={
            'User-Agent': 'ddtp-sv-signed-reconciliation/1.0'}), timeout=30) as response:
        return response.read().decode('utf-8', 'replace')


def write_atomic(path, data):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    temp.replace(path)


def run(limit=20, interval=10):
    if not 1 <= limit <= 20 or interval < 10:
        raise ValueError('Bounded read-only pace required')
    verify_indexes()
    triage = json.loads(TRIAGE.read_text())
    if triage['signed_release_sha256'] != digest(INDEX / 'InRelease'):
        raise ValueError('Signed archive changed')
    saved, signed = saved_rows(ROOT, include_observed=True), signed_pairs()
    results = []
    last_request = 0.0
    def paced_get(url):
        nonlocal last_request
        wait = interval - (time.monotonic() - last_request)
        if last_request and wait > 0:
            time.sleep(wait)
        last_request = time.monotonic()
        return get(url)
    for triaged in triage['targeted_rows'][:limit]:
        name, source, candidate = (triaged[k] for k in
            ('package', 'source_sha256', 'older_live_candidate_sha256'))
        older = saved.get((name, source, candidate))
        signed_row = signed.get(triaged['description_md5'])
        if (older is None or signed_row is None or candidate_sha(older) != candidate
            or sha(older['original_short'], older['original_long']) != source
            or candidate_sha(signed_row) != triaged['signed_candidate_sha256']
            or text_key(older['original_short'], older['original_long']) !=
               text_key(signed_row['original_short'], signed_row['original_long'])):
            raise ValueError('Stale source or candidate evidence: ' + name)
        result = dict(package=name, popcon_rank=triaged['popcon_rank'],
                      source_sha256=source, older_candidate_sha256=candidate,
                      signed_candidate_sha256=candidate_sha(signed_row),
                      signed_description_md5=triaged['description_md5'],
                      checked_at=time.time(), read_only=True)
        desc = older.get('description_id')
        if not desc:
            try:
                url = 'https://ddtp.debian.org/ddt.cgi?' + urllib.parse.urlencode({'package': name})
                ids = list(dict.fromkeys(re.findall(r'ddt\.cgi\?desc_id=(\d+)', paced_get(url))))
                result['package_description_ids'] = ids
            except (OSError, ValueError) as exc:
                result.update(status='read_error', reason=str(exc)[:160])
                results.append(result)
                write_atomic(OUTPUT, dict(scope='read-only public DDTP; no account vote or signed publication inference',
                                          triage_sha256=digest(TRIAGE), signed_release_sha256=digest(INDEX/'InRelease'),
                                          rows=results))
                continue
            if len(ids) != 1:
                result['status'] = 'id_unresolved'
                results.append(result)
                write_atomic(OUTPUT, dict(scope='read-only public DDTP; no account vote or signed publication inference',
                                          triage_sha256=digest(TRIAGE), signed_release_sha256=digest(INDEX/'InRelease'),
                                          rows=results))
                print(name, result['status'], flush=True)
                continue
            desc = int(ids[0])
        result['description_id'] = int(desc)
        url = f'https://ddtp.debian.org/ddt.cgi?desc_id={int(desc)}&language=sv'
        try:
            source_text, swedish = parse_page(paced_get(url), name, desc)
            result.update(status=classify(source_text, swedish, older, signed_row),
                          public_source_sha256=sha(*source_text),
                          public_candidate_sha256=sha(*swedish) if swedish else None,
                          url=url)
        except (OSError, ValueError) as exc:
            result.update(status='read_error', reason=str(exc)[:160])
        results.append(result)
        write_atomic(OUTPUT, dict(scope='read-only public DDTP; no account vote or signed publication inference',
                                  triage_sha256=digest(TRIAGE), signed_release_sha256=digest(INDEX/'InRelease'),
                                  rows=results))
        print(name, result['status'], flush=True)
    return results


def resolve_unresolved(interval=10):
    """Resolve only the already inventoried ambiguous package IDs, without rereading others."""
    if interval < 10:
        raise ValueError('Bounded read-only pace required')
    verify_indexes()
    report = json.loads(OUTPUT.read_text())
    if report['signed_release_sha256'] != digest(INDEX/'InRelease'):
        raise ValueError('Signed archive changed')
    saved, signed = saved_rows(ROOT, include_observed=True), signed_pairs()
    last_request = 0.0
    for row in report['rows']:
        if row['status'] != 'id_unresolved':
            continue
        ids = row.get('package_description_ids', [])
        if not 1 < len(ids) <= 5:
            continue
        key = (row['package'], row['source_sha256'], row['older_candidate_sha256'])
        older, signed_row = saved[key], signed[row['signed_description_md5']]
        matches = []
        for desc in ids:
            wait = interval - (time.monotonic() - last_request)
            if last_request and wait > 0:
                time.sleep(wait)
            last_request = time.monotonic()
            url = f'https://ddtp.debian.org/ddt.cgi?desc_id={int(desc)}&language=sv'
            try:
                source_text, swedish = parse_page(get(url), row['package'], desc)
                if text_key(*source_text) == text_key(older['original_short'], older['original_long']):
                    matches.append(dict(description_id=int(desc),
                                        status=classify(source_text, swedish, older, signed_row),
                                        public_source_sha256=sha(*source_text),
                                        public_candidate_sha256=sha(*swedish) if swedish else None,
                                        url=url))
            except (OSError, ValueError) as exc:
                row.setdefault('id_errors', []).append(dict(description_id=int(desc),
                                                             reason=str(exc)[:160]))
        if len(matches) == 1:
            row.update(matches[0])
        else:
            row['source_matching_ids'] = matches
            row['status'] = 'id_unresolved'
        row['checked_at'] = time.time()
        write_atomic(OUTPUT, report)
        print(row['package'], row['status'], flush=True)
    return report['rows']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=20)
    parser.add_argument('--interval', type=float, default=10)
    parser.add_argument('--resolve-unresolved', action='store_true')
    args = parser.parse_args()
    if args.resolve_unresolved:
        resolve_unresolved(args.interval)
    else:
        run(args.limit, args.interval)
