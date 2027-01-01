"""Shared backoff for transport failures, distinct from package-level failures."""
import json
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json

PATH=Path(__file__).with_name('DDTP-network-backoff.json')
def transport_error(exc):
    if isinstance(exc, (TimeoutError, ConnectionError)):
        return True
    message=str(exc).lower()
    if any(f'fetch http {code}' in message for code in (502,503,504)):
        return True
    return any(s in message for s in ('connection error:', 'urlopen error',
               'temporary failure in name resolution', 'name or service not known',
               'connection timed out', 'read operation timed out', 'connection reset by peer',
               'remote end closed connection'))

def waiting(path=PATH,now=None):
    try:
        row=json.loads(path.read_text())
        return row if row['retry_after']>(time.time() if now is None else now) else None
    except (OSError,ValueError,KeyError,TypeError):
        return None

def record_failure(path=PATH,now=None):
    now=time.time() if now is None else now
    try: count=int(json.loads(path.read_text()).get('failures',0))+1
    except (OSError,ValueError,TypeError):count=1
    delay=min(1200,300*2**min(count-1,2))
    row=dict(failures=count,retry_after=now+delay)
    write_json(path,row)
    return row

def clear(path=PATH):
    path.unlink(missing_ok=True)
