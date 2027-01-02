#!/usr/bin/env python3
"""Drain explicitly reviewed public corrections, one paced owner submission at a time."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_submit_public_correction import submit_correction, resumable_fetch
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent
QUEUE = ROOT / 'DDTP-public-correction-queue.json'
STATE = ROOT / 'DDTP-public-correction-queue-state.json'

def read_json(path, default):
    return json.loads(path.read_text()) if path.exists() else default

def artifacts(entry):
    names = ('batch', 'comparison', 'observations', 'receipt')
    paths = []
    for key in names:
        name = entry[key]
        if not isinstance(name, str) or Path(name).name != name or name in ('.', '..'):
            raise ValueError('Invalid artifact name')
        paths.append(ROOT / name)
    batch, comparison, observations, receipt = paths
    if hashlib.sha256(batch.read_bytes()).hexdigest() != entry['batch_sha256']:
        raise ValueError('Batch changed')
    if not comparison.exists() or not observations.exists():
        raise ValueError('Missing review evidence')
    row, = read_json(batch, [])
    if row['package'] != entry['package'] or int(row['description_id']) != int(entry['description_id']):
        raise ValueError('Package or description changed')
    return paths

def receipt_state(path, entry=None):
    if not path.exists():
        return 'absent'
    try:
        rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
        if not rows or rows[-1].get('status') != 'saved_verified':
            return 'uncertain'
        if entry:
            row, = read_json(ROOT / entry['batch'], [])
            last = rows[-1]
            if (last.get('package') != entry['package']
                or last.get('description_id') != int(entry['description_id'])
                or last.get('source_sha256') != row.get('source_sha256')
                or last.get('candidate_sha256') != candidate_sha(row)):
                return 'uncertain'
        return 'saved_verified'
    except ValueError:
        return 'uncertain'

def discover_reviewed(queue):
    """Enqueue only exact, separately compared proposals with current tool reports."""
    known = {entry['batch_sha256'] for entry in queue}
    observation_files = {}
    for path in sorted(ROOT.glob('DDTP-advisory-next-public-observations-*.jsonl')):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        # Prefer preserved snapshots when a live observation file has the same hash.
        if digest not in observation_files or '-snapshot-' in path.name:
            observation_files[digest] = path
    added = []
    for comparison in sorted(ROOT.glob('DDTP-public-correction-*-comparison.json')):
        batch = comparison.with_name(comparison.name.removesuffix('-comparison.json') + '.json')
        try:
            raw = batch.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if digest in known:
                continue
            row, = json.loads(raw)
            evidence = read_json(comparison, {})
            reviewed, = evidence['rows']
            observations = observation_files[evidence['observation_sha256']]
            qa = read_json(batch.with_name(batch.stem + '-alla-granskningar.json'), {})
            if (evidence['input_sha256'] != digest
                or reviewed['package'] != row['package']
                or reviewed['source_sha256'] != row['source_sha256']
                or reviewed['candidate_sha256'] != candidate_sha(row)
                or reviewed['finding'] != 'semantically_equivalent'
                or row['public_observation_sha256'] != evidence['observation_sha256']
                or qa.get('batch_sha256') != digest
                or qa.get('all_five_reports_current') != 1 or qa.get('lint_errors')):
                continue
            receipt = batch.with_name(batch.stem + '-submission.jsonl')
            queue.append(dict(package=row['package'], description_id=row['description_id'],
                popcon_rank=row.get('popcon_rank'), batch=batch.name, comparison=comparison.name,
                observations=observations.name, receipt=receipt.name, batch_sha256=digest))
            known.add(digest)
            added.append(row['package'])
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return added


def main(dry_run=False):
    with (ROOT / '.ddtp-public-correction-queue.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        queue = read_json(QUEUE, [])
        added = discover_reviewed(queue)
        if added and not dry_run:
            write_json(QUEUE, queue)
            print('Discovered reviewed corrections:', ', '.join(added), flush=True)
        state = read_json(STATE, {})
        now = time.time()
        withdrawn = set()
        for entry in queue:
            key = entry['batch_sha256']
            hold = ROOT / 'DDTP-public-correction-holds' / f"{int(entry['description_id'])}-reason.txt"
            if hold.is_file() and not (ROOT / entry['receipt']).exists():
                withdrawn.add(key)
                if not dry_run and state.get(key, {}).get('status') != 'withdrawn':
                    state[key] = dict(status='withdrawn', package=entry['package'],
                                      checked_at=now, reason=hold.read_text().strip())
        if withdrawn and not dry_run:
            write_json(STATE, state)
        for entry in sorted(queue, key=lambda x: (int(x.get('popcon_rank') or 2147483647), x['package'])):
            key = entry['batch_sha256']
            if key in withdrawn:
                continue
            previous = state.get(key, {})
            try:
                batch, comparison, observations, receipt = artifacts(entry)
                current = receipt_state(receipt, entry)
                if current != 'absent':
                    # A fetch-only form mismatch can be rechecked once. The submitter
                    # revalidates the live source, translation and receipt before writing.
                    row, = read_json(batch, [])
                    recover = (current == 'uncertain' and previous.get('status') == 'held'
                               and previous.get('error') == 'Fetched form differs; reconcile before retrying'
                               and not previous.get('recovery_attempted'))
                    if recover:
                        try:
                            recover = resumable_fetch(receipt, row, True)
                        except ValueError:
                            recover = False
                    if recover:
                        if dry_run:
                            print('Recoverable fetch:', entry['package'], flush=True)
                            return
                        state[key] = dict(status='held', package=entry['package'], recovery_attempted=True,
                                          checked_at=now, error='Recovery in progress; reconcile if interrupted')
                        write_json(STATE, state)
                        try:
                            submit_correction(batch, comparison, observations, receipt, resume_fetched=True)
                        except Exception as exc:
                            state[key]['error'] = str(exc)[:300]
                        if receipt_state(receipt, entry) == 'saved_verified':
                            state[key] = dict(status='saved_verified', package=entry['package'],
                                              checked_at=time.time(), recovery_attempted=True)
                        write_json(STATE, state)
                        return
                    state[key] = dict(previous, status='saved_verified' if current == 'saved_verified' else 'held',
                                      package=entry['package'], checked_at=now)
                    if not dry_run:
                        write_json(STATE, state)
                    continue
                if previous.get('status') in ('held', 'saved_verified') or previous.get('retry_after', 0) > now:
                    continue
                if dry_run:
                    print('Eligible:', entry['package'], flush=True)
                    return
                submit_correction(batch, comparison, observations, receipt)
                current = receipt_state(receipt, entry)
                state[key] = dict(package=entry['package'],
                    status='saved_verified' if current == 'saved_verified' else 'held' if current == 'uncertain' else 'deferred',
                    checked_at=time.time(), retry_after=time.time()+21600 if current == 'absent' else 0)
            except Exception as exc:
                current = receipt_state(ROOT / entry['receipt']) if Path(entry.get('receipt', '')).name == entry.get('receipt') else 'uncertain'
                state[key] = dict(package=entry['package'],
                    status='held' if current != 'absent' else 'deferred',
                    error=str(exc)[:300], checked_at=time.time(), retry_after=time.time()+3600)
                print(entry['package'], state[key]['status'], type(exc).__name__, flush=True)
            if not dry_run:
                write_json(STATE, state)
            # One network attempt per invocation. Invalid entries do not stop the queue.
            if state[key]['status'] != 'held' and state[key]['status'] != 'saved_verified':
                return
            if receipt_state(ROOT / entry['receipt']) != 'absent':
                return

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true')
    main(parser.parse_args().dry_run)
