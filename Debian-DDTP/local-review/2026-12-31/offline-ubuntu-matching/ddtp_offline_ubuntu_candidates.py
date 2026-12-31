#!/usr/bin/env python3
"""Cache exact Ubuntu matches against the signed Debian source index."""
import csv
import hashlib
import json
import os
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, verify_indexes
from ddtp_build_ubuntu_archive_queue import build

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / '.ddtp-offline-ubuntu-candidates.jsonl'
MANIFEST = ROOT / '.ddtp-offline-ubuntu-candidates.manifest.json'
RANKS = ROOT / '.ddtp-current-popcon.tsv'
EXPORT = ROOT / 'ubuntu_debian_forky_kandidater.jsonl'


def file_sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def release_sha():
    return file_sha(INDEX / 'InRelease')


def main():
    key = dict(release_sha256=release_sha(), ranking_sha256=file_sha(RANKS),
               export_sha256=file_sha(EXPORT))
    if CACHE.exists() and MANIFEST.exists():
        previous = json.loads(MANIFEST.read_text())
        if all(previous.get(k) == v for k, v in key.items()):
            print('Offline Ubuntu cache current', flush=True)
            return
    verify_indexes()
    with RANKS.open() as stream:
        ranks = list(csv.DictReader(stream, delimiter='\t'))
    with EXPORT.open() as stream:
        rows, counts = build(INDEX, ranks, (json.loads(line) for line in stream if line.strip()))
    temporary = CACHE.with_suffix('.tmp')
    with temporary.open('w') as stream:
        for row in rows:
            row.update(ubuntu_short=row.pop('candidate_short'),
                       ubuntu_paragraphs=row.pop('candidate_paragraphs'),
                       description_id=None)
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
    os.replace(temporary, CACHE)
    key['count'] = len(rows)
    key['cache_sha256'] = file_sha(CACHE)
    temporary = MANIFEST.with_suffix('.tmp')
    temporary.write_text(json.dumps(key, indent=2) + '\n')
    os.replace(temporary, MANIFEST)
    print('Offline signed Ubuntu candidates:', len(rows), dict(counts), flush=True)


def candidates():
    if not CACHE.exists() or not MANIFEST.exists():
        return []
    manifest = json.loads(MANIFEST.read_text())
    if manifest.get('release_sha256') != release_sha():
        return []
    if manifest.get('cache_sha256') != file_sha(CACHE):
        raise ValueError('Offline Ubuntu cache checksum mismatch')
    with CACHE.open() as stream:
        return [json.loads(line) for line in stream if line.strip()]


if __name__ == '__main__':
    main()
