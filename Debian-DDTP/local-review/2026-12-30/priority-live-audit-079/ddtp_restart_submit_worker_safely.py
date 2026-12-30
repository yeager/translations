#!/usr/bin/env python3
"""Reload the submission worker after its current child finishes."""
import os
import signal
import subprocess
import time
from pathlib import Path

UNIT = 'ddtp-archive-submit-worker.service'


def systemctl(*args, check=True):
    return subprocess.run(['systemctl', '--user', *args], text=True,
                          capture_output=True, check=check)


def process_state(pid):
    try:
        # The command name may contain spaces or parentheses.
        return Path(f'/proc/{pid}/stat').read_text().rsplit(')', 1)[1].split()[0]
    except (OSError, IndexError):
        return None


def children(pid):
    try:
        return [int(x) for x in Path(f'/proc/{pid}/task/{pid}/children').read_text().split()]
    except OSError:
        return []


def main():
    pid = int(systemctl('show', UNIT, '-p', 'MainPID', '--value').stdout.strip() or 0)
    if not pid:
        print('Worker already stopped', flush=True)
        return
    command = Path(f'/proc/{pid}/cmdline').read_bytes().split(b'\0')
    if not any(x.endswith(b'/ddtp_archive_submit_worker.py') for x in command):
        raise RuntimeError('Unexpected worker process')
    paused = False
    try:
        os.kill(pid, signal.SIGSTOP)
        paused = True
        print('Parent paused between child launches', flush=True)
        deadline = time.monotonic() + 1200
        while any(process_state(child) not in (None, 'Z') for child in children(pid)):
            if time.monotonic() > deadline:
                raise TimeoutError('Child still running; leaving worker in place')
            time.sleep(2)
        current = int(systemctl('show', UNIT, '-p', 'MainPID', '--value').stdout.strip() or 0)
        if current != pid:
            raise RuntimeError('Worker changed while waiting')
        # Resume before stopping so systemd can terminate the parent normally.
        # It may reap its finished child, but no write is in flight.
        systemctl('stop', UNIT)
        paused = False
        systemctl('start', '--no-block', UNIT)
        print('Worker restarted with current code', flush=True)
    finally:
        if paused and process_state(pid) == 'T':
            os.kill(pid, signal.SIGCONT)


if __name__ == '__main__':
    main()
