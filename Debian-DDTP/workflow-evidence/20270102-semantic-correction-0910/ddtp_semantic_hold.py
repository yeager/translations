"""Hold only exact, locally identified defective source/translation revisions."""
import json
from functools import lru_cache
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha

PATH = Path(__file__).with_name('DDTP-semantic-holds.json')

@lru_cache(maxsize=1)
def _load(mtime_ns, size):
    return json.loads(PATH.read_text())

def semantic_hold(row):
    try:
        stat = PATH.stat()
    except FileNotFoundError:
        return None
    entries = _load(stat.st_mtime_ns, stat.st_size).get(row['package'], [])
    return next((e['reason'] for e in entries
                 if e['source_sha256'] == row.get('source_sha256')
                 and e['candidate_sha256'] == candidate_sha(row)), None)
