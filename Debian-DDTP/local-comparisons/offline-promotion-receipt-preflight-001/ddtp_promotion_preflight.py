"""Classify archived offline revisions before paced live promotion lookup.

This never establishes a replacement receipt. It only avoids a remote lookup
that the existing changed-source gate would reject after the lookup.
"""
import json
import time


def latest_receipts(path):
    latest = {}
    if not path.exists():
        return latest
    with path.open() as stream:
        for line in stream:
            if not line.endswith('\n'):
                break  # Match the submission journal's complete-line contract.
            entry = json.loads(line)
            if entry.get('package'):
                latest[entry['package']] = entry
    return latest


def classify(rows, archived, receipts):
    """Return lookup candidates and exact keys blocked by the old gate.

    `archived` maps package to staged source hashes. A newer source for an
    archived package requires the latest saved_verified predecessor receipt.
    Exact-source archived rows remain with the established existing-stage path.
    """
    allowed, deferred = [], []
    for row in rows:
        name, source, candidate, _ = row
        prior = receipts.get(name)
        if (name in archived and source not in archived[name]
                and (not prior or prior.get('status') != 'saved_verified')):
            deferred.append((name, source, candidate))
        else:
            allowed.append(row)
    return allowed, deferred


def defer_unreceipted(db, rows, archived, receipts, now=None):
    """Delay only cases that the existing replacement gate must reject."""
    now = time.time() if now is None else now
    allowed, deferred = classify(rows, archived, receipts)
    if deferred:
        with db:
            db.executemany("UPDATE jobs SET retry=? WHERE package=? AND source=? "
                           "AND candidate=? AND status IN ('assistant_compared','local_compared') "
                           "AND retry<=?",
                           [(now+3600,*key,now) for key in deferred])
    return allowed, len(deferred)
