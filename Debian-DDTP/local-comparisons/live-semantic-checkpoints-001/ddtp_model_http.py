"""Bounded retries for transient local inference failures."""
import json
import fcntl
import os
import random
import sqlite3
import time
import uuid
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

MODEL_LOCK = Path(os.environ.get('DDTP_MODEL_LOCK',
    str(Path(__file__).resolve().with_name('.ddtp-model-inference.lock'))))


class ModelContextExceeded(ValueError):
    """The supplied prompt exceeds the local model context window."""


@contextmanager
def model_slot(path=MODEL_LOCK, wait_seconds=None):
    """Reserve admission for a waiting background review until the slot drains."""
    if wait_seconds is None:
        wait_seconds = 1800 if os.environ.get('DDTP_MODEL_PRIORITY') == 'background' else 900
        if os.environ.get('DDTP_MODEL_WAIT_SECONDS'):
            wait_seconds = min(wait_seconds, max(1, int(os.environ['DDTP_MODEL_WAIT_SECONDS'])))
    with _model_slot(path, wait_seconds):
        yield


@contextmanager
def _protocol_slot(path, wait_seconds, background):
    """Queue callers locally before starting the HTTP inference timeout.

    The local server has one inference slot. Concurrent HTTP requests otherwise
    spend their timeout waiting in the server queue.
    """
    deadline = time.monotonic() + wait_seconds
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


def _process_start(pid):
    """Distinguish a live process from a reused PID on Linux."""
    try:
        fields = Path(f'/proc/{pid}/stat').read_text().rsplit(')', 1)[1].split()
        return None if fields[0] == 'Z' else fields[19]
    except (FileNotFoundError, ProcessLookupError, IndexError):
        return None


def _retry_busy(operation, deadline):
    """Retry short SQLite transactions when other model workers contend."""
    while True:
        try:
            return operation()
        except sqlite3.OperationalError as exc:
            if ('locked' not in str(exc).lower() and 'busy' not in str(exc).lower()
                    or time.monotonic() >= deadline):
                raise
            time.sleep(min(random.uniform(0.05, 0.3), max(0, deadline-time.monotonic())))


@contextmanager
def _queued_turn(path, deadline, background):
    """Admit one waiter at a time, with a bounded foreground preference."""
    db = sqlite3.connect(str(path)+'.queue.sqlite3', timeout=0.25)
    ticket = uuid.uuid4().hex
    registered = False
    try:
        def register():
            with db:
                db.execute('''CREATE TABLE IF NOT EXISTS tickets (
                    seq INTEGER PRIMARY KEY AUTOINCREMENT, token TEXT UNIQUE,
                    pid INTEGER, started TEXT, background INTEGER, granted INTEGER DEFAULT 0)''')
                db.execute('CREATE TABLE IF NOT EXISTS policy (id INTEGER PRIMARY KEY, foreground INTEGER)')
                db.execute('INSERT OR IGNORE INTO policy VALUES (1,0)')
                db.execute('INSERT INTO tickets(token,pid,started,background) VALUES (?,?,?,?)',
                           (ticket, os.getpid(), _process_start(os.getpid()), int(background)))
        _retry_busy(register, deadline)
        registered = True

        def try_grant():
            with db:
                db.execute('BEGIN IMMEDIATE')
                for token,pid,start in db.execute('SELECT token,pid,started FROM tickets').fetchall():
                    if start is None or _process_start(pid) != start:
                        db.execute('DELETE FROM tickets WHERE token=?', (token,))
                waiting = db.execute('SELECT token,background,granted FROM tickets ORDER BY seq').fetchall()
                streak = db.execute('SELECT foreground FROM policy WHERE id=1').fetchone()[0]
                active = next((t for t,_,granted in waiting if granted), None)
                foreground = next((t for t,b,g in waiting if not b and not g), None)
                back = next((t for t,b,g in waiting if b and not g), None)
                chosen = back if back and (not foreground or streak >= 3) else foreground or back
                if active is None and chosen == ticket:
                    db.execute('UPDATE tickets SET granted=1 WHERE token=?', (ticket,))
                    db.execute('UPDATE policy SET foreground=? WHERE id=1',
                               (0 if background else min(3, streak+1),))
                    return True
            return False
        while True:
            if _retry_busy(try_grant, deadline):
                break
            if time.monotonic() >= deadline:
                raise TimeoutError('Local model inference queue busy')
            time.sleep(min(random.uniform(0.7, 1.3), max(0, deadline-time.monotonic())))
        yield
    finally:
        try:
            def unregister():
                with db:
                    db.execute('DELETE FROM tickets WHERE token=?', (ticket,))
            if registered:
                _retry_busy(unregister, time.monotonic()+10)
        finally:
            db.close()


@contextmanager
def _fair_slot(path, wait_seconds, background):
    """Queue before the legacy protocol so waiters cannot reserve its locks."""
    deadline = time.monotonic() + wait_seconds
    with _queued_turn(path, deadline, background):
        # Retain the old locks while older worker processes are still running.
        with _protocol_slot(path, max(0, deadline-time.monotonic()), background):
            yield


@contextmanager
def _model_slot(path, wait_seconds=900):
    with _fair_slot(path, wait_seconds, os.environ.get('DDTP_MODEL_PRIORITY') == 'background'):
        yield


def transient_model_error(message):
    message = str(message).lower()
    return any(s in message for s in (
        'http error 502', 'http error 503', 'http error 504', 'connection refused',
        'timed out', 'timeout', 'local model inference queue busy'))


def request_json(request, timeout=600):
    if os.environ.get('DDTP_MODEL_HTTP_TIMEOUT'):
        timeout = min(timeout, max(1, int(os.environ['DDTP_MODEL_HTTP_TIMEOUT'])))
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
