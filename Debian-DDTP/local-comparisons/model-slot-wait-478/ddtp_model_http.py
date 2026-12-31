"""Bounded retries for transient local inference failures."""
import json
import fcntl
import os
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

MODEL_LOCK = Path(__file__).resolve().with_name('.ddtp-model-inference.lock')


class ModelContextExceeded(ValueError):
    """The supplied prompt exceeds the local model context window."""


@contextmanager
def model_slot(path=MODEL_LOCK, wait_seconds=None):
    """Give waiting live reviews priority at each background request boundary."""
    background = os.environ.get('DDTP_MODEL_PRIORITY') == 'background'
    if wait_seconds is None:
        wait_seconds = 30 if background else 900
    deadline = time.monotonic() + wait_seconds
    with Path(str(path) + '.foreground').open('a') as foreground:
        mode = fcntl.LOCK_EX if background else fcntl.LOCK_SH
        while True:
            try:
                fcntl.flock(foreground, mode | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError('Local model inference queue busy')
                time.sleep(min(0.5, max(0, deadline - time.monotonic())))
        if background:
            # Release the announcement lock before inference so new live
            # callers can announce themselves while this request runs.
            fcntl.flock(foreground, fcntl.LOCK_UN)
        try:
            with _model_slot(path, max(0, deadline - time.monotonic())):
                yield
        finally:
            fcntl.flock(foreground, fcntl.LOCK_UN)


@contextmanager
def _model_slot(path=MODEL_LOCK, wait_seconds=900):
    """Queue callers locally before starting the HTTP inference timeout.

    The local server has one inference slot. Concurrent HTTP requests otherwise
    spend their timeout waiting in the server queue.
    """
    deadline = time.monotonic() + wait_seconds
    background = os.environ.get('DDTP_MODEL_PRIORITY') == 'background'
    def acquire(handle, mode):
        while True:
            try:
                fcntl.flock(handle, mode | fcntl.LOCK_NB)
                return
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError('Local model inference queue busy')
                time.sleep(min(0.5, max(0, deadline - time.monotonic())))
    # A waiting background caller closes admission to new critical callers.
    # Existing critical callers drain first. This prevents an indefinitely
    # replenished critical queue from starving background review.
    with (Path(str(path)+'.admission').open('a') as admission,
          Path(str(path)+'.priority').open('a') as priority, path.open('a') as lock):
        if background:
            # Never hold the priority lock while waiting for an older caller
            # that has not yet adopted the priority protocol.
            acquire(admission, fcntl.LOCK_EX)
            try:
                acquire(priority, fcntl.LOCK_EX)
                try:
                    acquire(lock, fcntl.LOCK_EX)
                except BaseException:
                    fcntl.flock(priority, fcntl.LOCK_UN)
                    raise
            except BaseException:
                fcntl.flock(admission, fcntl.LOCK_UN)
                raise
        else:
            acquire(admission, fcntl.LOCK_SH)
            try:
                acquire(priority, fcntl.LOCK_SH)
            finally:
                fcntl.flock(admission, fcntl.LOCK_UN)
        try:
            if not background:
                acquire(lock, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)
        finally:
            fcntl.flock(priority, fcntl.LOCK_UN)
            if background:
                fcntl.flock(admission, fcntl.LOCK_UN)


def transient_model_error(message):
    message = str(message).lower()
    return any(s in message for s in (
        'http error 502', 'http error 503', 'http error 504', 'connection refused',
        'timed out', 'timeout', 'local model inference queue busy'))


def request_json(request, timeout=600):
    with model_slot():
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    return json.load(response)
            except urllib.error.HTTPError as exc:
                if exc.code == 400:
                    body = exc.read().decode('utf-8', 'replace').lower()
                    if 'context size' in body or 'context window' in body:
                        raise ModelContextExceeded('Local model context exceeded') from exc
                if exc.code not in (502, 503, 504) or attempt == 3:
                    raise
            except urllib.error.URLError as exc:
                if not isinstance(exc.reason, ConnectionRefusedError) or attempt == 3:
                    raise
            time.sleep((2, 5, 10)[attempt])
