"""Resumable, bounded local comparisons for long DDTP descriptions."""
import json
import time

from ddtp_model_account_review import compare_segments, segments


def chunks(item, max_chars=3600, max_segments=12):
    pairs = segments(item)
    groups = []
    current = []
    size = 0
    for pair in pairs:
        n = len(pair[0]) + len(pair[1])
        if n > max_chars:
            raise ValueError("Individual segment exceeds review limit")
        if current and (size + n > max_chars or len(current) >= max_segments):
            groups.append(current)
            current, size = [], 0
        current.append(pair)
        size += n
    if current:
        groups.append(current)
    return groups


def step(db, row):
    """Persist one comparison chunk. A verdict never covers unreviewed segments."""
    name, source, candidate, item = row
    db.execute("""CREATE TABLE IF NOT EXISTS comparison_chunks (
        package TEXT, source TEXT, candidate TEXT, pass INTEGER, part INTEGER,
        result TEXT, PRIMARY KEY(package,source,candidate,pass,part))""")
    key = (name, source, candidate)
    try:
        groups = chunks(item)
    except ValueError as exc:
        with db:
            db.execute("UPDATE jobs SET status='needs_check', evidence=? WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                       (json.dumps({'reason': str(exc)}), *key))
        return 'needs_check'
    if not groups:
        return 'empty'
    saved = {(p, i): json.loads(result) for p, i, result in db.execute(
        'SELECT pass,part,result FROM comparison_chunks WHERE package=? AND source=? AND candidate=?', key)}
    for pass_no, label in enumerate(('yeager', 'malin')):
        for index, group in enumerate(groups):
            if (pass_no, index) in saved:
                continue
            result = compare_segments(group, label, labels=[name] * len(group))
            if len(result) != len(group):
                raise ValueError('Incomplete chunk comparison')
            with db:
                db.execute('INSERT OR REPLACE INTO comparison_chunks VALUES(?,?,?,?,?,?)',
                           (*key, pass_no, index, json.dumps(result, ensure_ascii=False)))
                if any(r['verdict'] != 'equivalent' for r in result):
                    db.execute("UPDATE jobs SET status='needs_check', evidence=? WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                               (json.dumps({'reason': 'Chunk requires correction', 'pass': pass_no, 'part': index,
                                            'result': result}, ensure_ascii=False), *key))
                    return 'needs_check'
            return 'chunk_saved'
    passes = []
    for pass_no in range(2):
        merged = [r for i in range(len(groups)) for r in saved[(pass_no, i)]]
        passes.append([dict(r, index=i) for i, r in enumerate(merged)])
    entry = dict(package=name, source_sha256=source, candidate_sha256=candidate,
                 origin='offline-signed-cache', model='qwen3-local',
                 protocol='local-chunk-comparison-v1', item=item, first=passes[0],
                 second=passes[1], status='compared', compared_at=time.time(),
                 independent_account_review=False)
    with db:
        db.execute("UPDATE jobs SET status='local_compared', evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                   (json.dumps(entry, ensure_ascii=False), *key))
    return 'compared'
