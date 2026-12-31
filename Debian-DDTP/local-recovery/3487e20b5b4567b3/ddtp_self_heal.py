#!/usr/bin/env python3
"""Retry explicitly allowlisted DDTP background jobs with bounded backoff."""
import fcntl
import json
import subprocess
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
STATE = ROOT / 'DDTP-self-heal-status.json'
# Local preparation and archival only. Never add account approval or submission jobs.
UNITS = (
    'ddtp-reviewed-publisher.service', 'ddtp-correction-archive.service',
    'ddtp-review-receipt-archive.service', 'ddtp-public-readback-archive.service',
    'ddtp-offline-prepare.service', 'ddtp-offline-model.service',
    'ddtp-offline-promote.service', 'ddtp-offline-draft-producer.service',
)

def systemctl(*args):
    try:
        return subprocess.run(['systemctl', '--user', *args], capture_output=True,
                              text=True, timeout=12)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return subprocess.CompletedProcess(args, 1, '', str(exc))

def parse_units(output):
    result = {}
    for block in output.strip().split('\n\n'):
        props = dict(line.split('=', 1) for line in block.splitlines() if '=' in line)
        if 'Id' in props:
            result[props['Id']] = props
    return result

def main():
    with (ROOT / '.ddtp-self-heal.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        try:
            previous = json.loads(STATE.read_text()) if STATE.exists() else {}
        except (ValueError, OSError):
            previous = {}
        # One bounded query avoids accumulating per-unit timeouts.
        query = systemctl('show', *UNITS, '-p', 'Id', '-p', 'ActiveState', '-p', 'Result')
        if query.returncode:
            print('Systemd query failed; leaving recovery state unchanged', flush=True)
            return
        properties = parse_units(query.stdout)
        now, result, retries = time.time(), {}, []
        for unit in UNITS:
            props = properties.get(unit, {})
            state = props.get('ActiveState')
            old = previous.get(unit, {})
            if not state:
                result[unit] = dict(state='query_error')
                continue
            if state != 'failed':
                # Preserve backoff during a retry until systemd reports its outcome.
                result[unit] = dict(state=state,
                    attempts=old.get('attempts', 0) if state == 'activating' else 0,
                    retry_after=old.get('retry_after', 0) if state == 'activating' else 0)
                continue
            attempts = old.get('attempts', 0)
            retry = old.get('retry_after', 0)
            if now >= retry:
                retries.append(unit)
            result[unit] = dict(state=state, reason=props.get('Result'),
                                attempts=attempts, retry_after=retry)
        # One nonblocking start request, also bounded if the user bus is unavailable.
        if retries:
            action = systemctl('start', '--no-block', *retries)
            for unit in retries:
                record = result[unit]
                record['attempts'] += 1
                record['retry_after'] = now + min(3600, 300 * 2 ** min(record['attempts'] - 1, 4))
                print(unit, 'retry requested' if action.returncode == 0 else 'retry request failed', flush=True)
        write_json(STATE, result)

if __name__ == '__main__':
    main()
