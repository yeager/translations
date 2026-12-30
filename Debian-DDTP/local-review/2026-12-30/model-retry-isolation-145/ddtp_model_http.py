"""Bounded retries for transient local inference failures."""
import json
import fcntl
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

MODEL_LOCK = Path(__file__).resolve().with_name('.ddtp-model-inference.lock')


@contextmanager
def model_slot(path=MODEL_LOCK, wait_seconds=900):
    """Queue callers locally before starting the HTTP inference timeout.

    The local server has one inference slot. Concurrent HTTP requests otherwise
    spend their timeout waiting in the server queue.
    """
    deadline = time.monotonic() + wait_seconds
    with path.open('a') as lock:
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError('Local model inference queue busy')
                time.sleep(min(0.5, max(0, deadline - time.monotonic())))
        try:
            yield
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def transient_model_error(message):
    message = str(message).lower()
    return any(s in message for s in (
        'http error 502', 'http error 503', 'http error 504', 'connection refused',
        'timed out', 'timeout', 'local model inference queue busy'))


def request_json(request, timeout=240):
    with model_slot():
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    return json.load(response)
            except urllib.error.HTTPError as exc:
                if exc.code not in (502, 503, 504) or attempt == 3:
                    raise
            except urllib.error.URLError as exc:
                if not isinstance(exc.reason, ConnectionRefusedError) or attempt == 3:
                    raise
            time.sleep((2, 5, 10)[attempt])
