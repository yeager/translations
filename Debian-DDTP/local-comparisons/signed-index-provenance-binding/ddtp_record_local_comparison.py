#!/usr/bin/env python3
"""Bind a separately performed local semantic comparison to signed sources and QA."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_queue_correct_worker import sha, candidate_sha


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', type=Path)
    parser.add_argument('qa', type=Path)
    parser.add_argument('notes', type=Path, help='JSON map of package to semantic review note')
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    verify_indexes()
    rows = json.loads(args.batch.read_text())
    qa = json.loads(args.qa.read_text())
    notes = json.loads(args.notes.read_text())
    if qa['batch_sha256'] != digest(args.batch):
        raise ValueError('Stale QA')
    checks = {r['package']: r for r in qa['rows']}
    wanted = {(r['package'], r['description_md5']): r for r in rows}
    verified = set()
    for file in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, name, lines in descriptions(INDEX/file):
            row = wanted.get((name, md5))
            if row and lines and lines[0].startswith('Description-en: '):
                short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
                if ((short, long) == (row['original_short'], row['original_long'])
                        and hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5):
                    verified.add(name)
    findings = []
    for row in rows:
        name = row['package']
        source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
        check = checks[name]
        if (name not in verified or not notes.get(name) or source != row['source_sha256']
                or check['source_sha256'] != source or check['candidate_sha256'] != candidate
                or not check['all_five_reports_current'] or check['lint_errors'] or check['lint_warnings']):
            raise ValueError('Evidence mismatch: '+name)
        findings.append(dict(package=name, source_sha256=source, candidate_sha256=candidate,
                             finding='semantically_equivalent', note=notes[name]))
    index_hashes = {}
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        with (INDEX / filename).open('rb') as index:
            index_hashes[filename] = hashlib.file_digest(index, 'sha256').hexdigest()
    report = dict(batch=args.batch.name, batch_sha256=digest(args.batch), qa_sha256=digest(args.qa),
                  signed_index_release_sha256=digest(INDEX / 'InRelease'),
                  signed_english_index_sha256=index_hashes,
                  signed_source_verified=True, scope='Local comparison only',
                  timestamp=time.time(), rows=findings)
    with args.output.open('x') as out:
        json.dump(report, out, ensure_ascii=False, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
