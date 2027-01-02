#!/usr/bin/env python3
"""Drain locally source-compared signed corrections, one write per run."""
import fcntl
import csv
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import append
from ddtp_signed_write_history import blocks_write
from ddtp_queue_correct_worker import candidate_sha

ROOT = Path(__file__).resolve().parent
EVENTS = ROOT/'DDTP-signed-correction-queue.jsonl'
WRITES = ROOT/'DDTP-signed-force-submissions.jsonl'



def records(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def package_priority(row, ranks):
    """Signed inventory rows may omit Popcon rank. Use the current ranking."""
    return ranks.get(row['package'], row.get('popcon_rank') or 2147483647)


def review_ready(row, batch):
    """Use hash-bound reviews for newer immutable batches, not draft flags."""
    if not row.get('signed_previous_sha256'):
        return False
    if int(batch.stem[-3:]) < 580:
        return bool(row.get('language_checked') and row.get('review_note'))
    from ddtp_submit_signed_corrections import signed_previous
    try:
        # This verifies the author, separate review, QA and signed predecessor.
        signed_previous(row, batch)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return False
    return True


def unavailable_recently(row, evidence, now):
    """Only defer the exact proposal while a recent live absence is recorded."""
    from ddtp_queue_correct_worker import candidate_sha
    return (evidence.get('state') == 'no_live_description_ids'
            and evidence.get('read_only') is True
            and evidence.get('package') == row.get('package')
            and evidence.get('source_sha256') == row.get('source_sha256')
            and evidence.get('signed_previous_sha256') == row.get('signed_previous_sha256')
            and evidence.get('candidate_sha256') == candidate_sha(row)
            and evidence.get('release_sha256') == row.get('release_sha256')
            and 0 <= now-evidence.get('checked_at', 0) < 86400)


def current_attempt(name, started, history, candidate=None):
    return any(r.get('package') == name and r.get('timestamp', 0) >= started
               and r.get('status') == 'attempt_started'
               and (candidate is None or r.get('candidate_sha256') == candidate)
               for r in history)


def timeout_status(name, started, history):
    """A write started during this run requires reconciliation."""
    return 'needs_check' if current_attempt(name, started, history) else 'preflight_deferred'


def saved_revision_matches(row, records):
    """Recognize an exact verified save imported from another owner workflow."""
    receipt = records.get(row['package'], {})
    return (receipt.get('status') == 'saved_verified'
            and bool(receipt.get('description_id'))
            and receipt.get('source_sha256') == row.get('source_sha256')
            and receipt.get('candidate_sha256') == candidate_sha(row))


def main():
    with (ROOT/'.ddtp-signed-correction-queue.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        write_history = records(WRITES)
        writes = set()
        # The triage already reconciles live or equivalent revisions.
        triage = json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())
        reconciled = {(r['package'],r.get('source_sha256'),r.get('release_sha256'))
                      for r in triage.get('findings', [])
                      if r.get('status') in ('live_correction_saved',
                          'public_source_equivalent','live_source_equivalent')}
        # Earlier one-off corrections are also never replayed.
        writes.update(r['package'] for r in records(ROOT/'DDTP-zlib-force-submission.jsonl'))
        latest = {r['package']: r for r in records(EVENTS)}
        from ddtp_current_submitted_revisions import current_submitted_index
        submitted, _ = current_submitted_index(ROOT)
        availability_file = ROOT/'DDTP-signed-live-availability.json'
        availability = {}
        with (ROOT/'.ddtp-current-popcon.tsv').open() as stream:
            ranks = {r['paket']: int(r['popcon_rank'])
                     for r in csv.DictReader(stream, delimiter='\t')}
        if availability_file.exists():
            availability = {r['package']:r for r in json.loads(availability_file.read_text())}
        jobs = []
        seen = set()
        for path in sorted(ROOT.glob('DDTP-signed-qa-fixes-???.json'), reverse=True):
            if not path.name.removesuffix('.json')[-3:].isdigit() or int(path.stem[-3:]) < 7:
                continue
            batch = path.name
            for row in json.loads(path.read_text()):
                name = row['package']
                prior = latest.get(name, {})
                key = (name,row.get('source_sha256'),row.get('release_sha256'))
                if unavailable_recently(row, availability.get(name, {}), time.time()):
                    continue
                if name in seen:
                    continue
                seen.add(name)
                if saved_revision_matches(row, submitted):
                    if prior.get('batch') != batch or prior.get('status') != 'saved_verified':
                        append(EVENTS, dict(package=name, batch=batch, status='saved_verified',
                            evidence='current_submitted_index', timestamp=time.time()))
                    continue
                if (name in writes or blocks_write(name, candidate_sha(row), write_history)
                    or key in reconciled or not review_ready(row, path)
                    or (prior.get('batch') == batch and (
                        prior.get('status') in ('public_equivalent','public_source_equivalent',
                                                'superseded_public_verified',
                                                'saved_verified','needs_check')
                        or prior.get('timestamp',0) > time.time() - (
                            900 if prior.get('status') == 'preflight_deferred' else 86400)))):
                    continue
                jobs.append((package_priority(row, ranks),name,batch))
        for _, name, batch in sorted(jobs)[:3]:
            # Record before spawning. A crash requires reconciliation.
            started = time.time()
            append(EVENTS,dict(package=name,batch=batch,status='needs_check',timestamp=started))
            try:
                result = subprocess.run([sys.executable,str(ROOT/'ddtp_submit_signed_corrections.py'),
                    '--batch',batch,'--package',name,'--submit'],cwd=ROOT,
                    capture_output=True,text=True,timeout=600)
                output = (result.stdout+'\n'+result.stderr)
                if result.returncode == 0:
                    status = ('pending_exact' if 'Exact correction already pending' in output else
                              'public_equivalent' if 'Already public' in output else 'saved_verified')
                elif current_attempt(name, started, records(WRITES)):
                    status = 'needs_check'
                elif 'Work already pending' in output:
                    status = 'pending_elsewhere'
                elif 'Published previous revision differs' in output:
                    status = 'public_text_changed'
                elif 'DescriptionUnavailable' in output:
                    status = 'source_unavailable'
                else:
                    status = 'preflight_deferred'
            except (subprocess.TimeoutExpired,OSError):
                # Waiting for the shared lock or a read-only preflight can
                # time out without any write. Only a started write needs
                # reconciliation before another attempt.
                status = timeout_status(name, started, records(WRITES))
            append(EVENTS,dict(package=name,batch=batch,status=status,timestamp=time.time()))
            print(name,status,flush=True)
            if status in ('saved_verified','needs_check'):
                break


if __name__ == '__main__':
    main()
