#!/usr/bin/env python3
"""Bind preserved author and separate review evidence to exact queued revisions."""
import json
import time
from pathlib import Path
from ddtp_import_compared_drafts import ROOT, digest, local_evidence
from ddtp_import_agent_reviews import bound_separate_review
from ddtp_queue_correct_worker import sha, candidate_sha


def normalize_author(root, review_path):
    review = json.loads(review_path.read_text())
    if (Path(review.get('batch', '')).name != review.get('batch')
        or Path(review.get('qa_report', '')).name != review.get('qa_report')):
        return {}
    batch = root / review['batch']
    author_path = batch.with_name(batch.stem + '-author.json')
    if not author_path.exists():
        return {}
    author = json.loads(author_path.read_text())
    if (author.get('reviewer') != 'assistant-author-semantic-review'
        or author.get('signed_source_verified') is not True
        or review.get('signed_source_verified') is not True
        or author.get('batch') != review.get('batch')
        or author.get('batch_sha256') != digest(batch)
        or author.get('batch_sha256') != review.get('batch_sha256')
        or author.get('qa_sha256') != review.get('qa_sha256')
        or author.get('qa_report') != review.get('qa_report')
        or digest(root / author['qa_report']) != author['qa_sha256']):
        return {}
    rows = []
    for finding in author['rows']:
        if finding.get('finding') != 'semantically_equivalent':
            continue
        notes = [s['note'].strip() for s in finding.get('segments', [])
                 if isinstance(s.get('note'), str) and s['note'].strip()]
        if not notes:
            continue
        rows.append(dict(package=finding['package'], source_sha256=finding['source_sha256'],
                         candidate_sha256=finding['candidate_sha256'],
                         finding='semantically_equivalent', note=' '.join(notes)))
    key = digest(author_path)
    dest = root / ('DDTP-bound-author-' + key + '.json')
    normalized = dict(batch=author['batch'], batch_sha256=author['batch_sha256'],
                      qa_report=author['qa_report'], qa_sha256=author['qa_sha256'],
                      signed_source_verified=True, timestamp=time.time(),
                      author_report=author_path.name, author_sha256=key, rows=rows)
    if not dest.exists():
        try:
            with dest.open('x') as out:
                json.dump(normalized, out, ensure_ascii=False, indent=2)
                out.write('\n')
        except FileExistsError:
            pass
    saved = json.loads(dest.read_text())
    if any(saved.get(k) != normalized[k] for k in normalized if k != 'timestamp'):
        raise ValueError('Normalized author evidence changed')
    return {r['package']: (dest, r) for r in rows}


def bind(db, root=ROOT):
    count = 0
    for name, source, candidate, raw, status in db.execute("""
        SELECT package,source,candidate,item,status FROM jobs
        WHERE status IN ('qa_pending','model_pending') AND json_valid(item)
          AND json_type(item,'$.separate_local_review_report')='text'
          AND json_type(item,'$.local_comparison_report') IS NULL
        ORDER BY rank,package""").fetchall():
        item = json.loads(raw)
        if sha(item['original_short'], item['original_long']) != source or candidate_sha(item) != candidate:
            continue
        filename = item['separate_local_review_report']
        if Path(filename).name != filename:
            continue
        path = root / filename
        if not path.name.startswith('malin-independent-') or not path.exists():
            continue
        try:
            if digest(path) != item.get('separate_local_review_sha256'):
                continue
            authors = normalize_author(root, path)
            if name not in authors:
                continue
            normalized, _ = authors[name]
            review = json.loads(path.read_text())
            finding = next(r for r in review['rows'] if r['package'] == name)
            if finding.get('verdict') != 'equivalent':
                continue
            item.update(local_comparison_report=normalized.name,
                        local_comparison_sha256=digest(normalized),
                        separate_local_review_note=finding['note'])
            if not local_evidence(item, source, candidate, root):
                continue
            if not bound_separate_review(item, source, candidate, root):
                continue
        except (OSError, ValueError, KeyError, TypeError, StopIteration):
            continue
        with db:
            count += db.execute("""UPDATE jobs SET item=? WHERE package=? AND source=?
                AND candidate=? AND status=? AND item=?""",
                (json.dumps(item, ensure_ascii=False), name, source, candidate, status, raw)).rowcount
    return count


if __name__ == '__main__':
    from ddtp_offline_review import connect
    db = connect()
    try:
        print('Bound exact author and separate reviews', bind(db))
    finally:
        db.close()
