"""Durable package-level flags for failures that need investigation."""
import fcntl
import hashlib
import json
import os
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

PATH=Path(__file__).resolve().with_name('DDTP-package-needs-check.jsonl')

@lru_cache(maxsize=4)
def _read_blocked(path, modified_ns, size, inode):
    """Cache parsed immutable snapshots until the flags journal changes."""
    blocked=set()
    if path.exists():
        for line in path.read_text().splitlines():
            try:r=json.loads(line)
            except ValueError:continue
            key=(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
            if r.get('stage') in ('source_comparison','manual_hold'):
                blocked.add(key)
            elif r.get('stage')=='source_comparison_resolved':
                blocked.discard(key)
    return frozenset(blocked)


def blocked_revisions(path=PATH):
    """Explicit source-review holds apply only to the exact flagged revision."""
    try:
        stat=path.stat()
    except FileNotFoundError:
        return set()
    # Return a copy so callers cannot mutate the cached snapshot.
    return set(_read_blocked(path, stat.st_mtime_ns, stat.st_size, stat.st_ino))

def flag(package,stage,reason,source_sha256=None,candidate_sha256=None,path=PATH):
    row=dict(package=package,stage=stage,reason=str(reason)[:300],
             source_sha256=source_sha256,candidate_sha256=candidate_sha256)
    key=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()
    with path.open('a+',encoding='utf-8') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        f.seek(0)
        previous=[]
        for line in f:
            try:previous.append(json.loads(line))
            except ValueError:continue
        same=[r for r in previous if (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
              ==(package,source_sha256,candidate_sha256)]
        if same and same[-1].get('fingerprint')==key:return
        f.seek(0,2)
        f.write(json.dumps(dict(row,fingerprint=key,timestamp=time.time()),ensure_ascii=False)+'\n')
        f.flush()
        os.fsync(f.fileno())

def load_batch_rows(path):
    """Exclude invalid individual rows before priority selection."""
    from ddtp_send_parallel import validate
    from ddtp_queue_correct_worker import candidate_sha
    blocked=blocked_revisions()
    try:
        rows=json.loads(path.read_text())
        if not isinstance(rows,list):raise ValueError('Batch is not a list')
    except (OSError,ValueError) as exc:
        flag(path.name,'batch',exc)
        return []
    counts=Counter(r.get('package') for r in rows if isinstance(r,dict)
                   and isinstance(r.get('package'),str))
    valid=[]
    for r in rows:
        try:
            if not isinstance(r,dict):raise ValueError('Invalid row')
            if counts.get(r.get('package'),0)>1:raise ValueError('Duplicate package')
            validate(r)
            from ddtp_surface_language import issues as surface_issues
            problems=surface_issues(r)
            if problems:
                flag(r['package'],'manual_hold','; '.join(problems),
                     r['source_sha256'],candidate_sha(r))
                continue
            if (r['package'],r['source_sha256'],candidate_sha(r)) in blocked:
                continue
            valid.append(r)
        except (ValueError,TypeError,KeyError) as exc:
            item=r if isinstance(r,dict) else {}
            flag(item.get('package','?'), 'batch_row',exc,
                 item.get('source_sha256'))
    return valid
