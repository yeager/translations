#!/usr/bin/env python3
"""Refresh advisory Ubuntu matches against signed Debian and cached live sources.

No network writes. Every candidate still needs semantic comparisons and a fresh
live-source check at submission.
"""
import csv
import json
import os
import tempfile
from pathlib import Path

from ddtp_build_debian_fallback import verify_indexes
from ddtp_build_ubuntu_archive_queue import build
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha
from ddtp_replenish_source_selection import release_is_current
from ddtp_build_debian_fallback import INDEX
from ddtp_send_parallel import normalized
from ddtp_local_workbench import parts

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / 'DDTP-review-workbench-ubuntu-current-signed.json'


def join(candidates, live, staged, holds):
    result = []
    for row in candidates:
        name = row['package']
        source = live.get((name, row['description_md5']))
        if (name in staged or not source or source.get('status') != 'language_review'
                or not isinstance(source.get('description_id'), int)
                or source.get('source_sha256') != sha(source['original_short'], source['original_long'])
                or normalized(row['original_short']) != normalized(source['original_short'])
                or parts(row['original_long']) != parts(source['original_long'])
                or holds.get(name, {}).get('source_sha256') == source['source_sha256']
                or not row.get('ubuntu_sources') or not row.get('candidate_short')
                or len(row['candidate_paragraphs']) != len(parts(source['original_long']))
                or requires_scope_review(source['original_short'], source['original_long'])
                or RISK.search(source['original_short'] + ' ' + source['original_long'])):
            continue
        result.append(dict(
            **{k: source[k] for k in ('package', 'description_md5', 'description_id',
                'original_short', 'original_long', 'source_sha256')},
            popcon_rank=row['popcon_rank'], status='language_review',
            live_source_checked=True, language_checked=False, second_pass_checked=False,
            ubuntu_short=row['candidate_short'], ubuntu_paragraphs=row['candidate_paragraphs'],
            ubuntu_sources=row['ubuntu_sources'], ubuntu_upstream_reviewed=False,
            advisory_only=True, provenance='signed_forky_cached_live_ubuntu_match'))
    return sorted(result, key=lambda r: (r['popcon_rank'], r['package']))


def main():
    verify_indexes()
    if not release_is_current((INDEX / 'InRelease').read_text()):
        raise RuntimeError('Signed release expired')
    with (ROOT / '.ddtp-current-popcon.tsv').open() as stream:
        ranks = list(csv.DictReader(stream, delimiter='\t'))
    with (ROOT / 'ubuntu_debian_forky_kandidater.jsonl').open() as stream:
        candidates, counts = build(INDEX, ranks, map(json.loads, stream))
    live = {}
    for path in sorted(ROOT.glob('DDTP-popcon-*-live-preflight.jsonl'),
                       key=lambda p: p.stat().st_mtime):
        with path.open() as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                    if row.get('status') in ('language_review', 'published'):
                        live[row.get('package'), row.get('description_md5')] = row
                except (ValueError, KeyError):
                    continue
    staged = {r['package'] for r in json.loads(
        (ROOT / 'DDTP-separate-language-reviews.json').read_text())}
    holds = json.loads((ROOT / 'DDTP-source-holds.json').read_text())
    rows = join(candidates, live, staged, holds)
    data = (json.dumps(rows, ensure_ascii=False, indent=2) + '\n').encode()
    if not OUTPUT.exists() or OUTPUT.read_bytes() != data:
        fd, name = tempfile.mkstemp(prefix='.' + OUTPUT.name, dir=ROOT)
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(data)
            os.replace(name, OUTPUT)
        finally:
            Path(name).unlink(missing_ok=True)
    print(f'{len(rows)} exact cached-live Ubuntu candidates; {counts["unique_candidates"]} signed source matches')


if __name__ == '__main__':
    main()
