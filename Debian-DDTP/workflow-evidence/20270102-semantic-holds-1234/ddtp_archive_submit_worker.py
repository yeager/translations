#!/usr/bin/env python3
"""Drain explicitly reviewed archive batches; never manufacture review decisions."""
from ddtp_batch_paths import archive_batches, matching_batches
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from ddtp_revision_selection import replacements,obsolete,already_done
from ddtp_queue_correct_worker import candidate_sha
from ddtp_package_flags import load_batch_rows,flag
from ddtp_account_language_pass import load_passes
from ddtp_submission_readiness import ready
from ddtp_batch_qa import batch_checks, qa_row_ready
from ddtp_popcon_rank import package_rank
import ddtp_network_backoff as network
from ddtp_semantic_hold import semantic_hold

ROOT = Path(__file__).resolve().parent
JOURNAL = ROOT / 'DDTP-archive-yeager-submissions.jsonl'
STATUS = ROOT / 'DDTP-archive-worker-status.json'
PY = sys.executable
RETRY_STATE = ROOT / '.ddtp-batch-retry.json'

# The worker can run for hours. Refresh imported policy only between child
# executions, so an updated gate never requires interrupting a live write.
POLICY_FILES = (
    'ddtp_archive_submit_worker.py', 'ddtp_revision_selection.py',
    'ddtp_advisory_triage.py', 'ddtp_submission_readiness.py',
    'ddtp_account_language_pass.py', 'ddtp_package_flags.py',
    'ddtp_queue_correct_worker.py', 'ddtp_popcon_rank.py',
    'ddtp_batch_paths.py', 'ddtp_network_backoff.py',
    'ddtp_batch_qa.py', 'ddtp_semantic_hold.py', 'ddtp_submit_yeager_reviewed_archive.py',
)


def runtime_revision():
    return tuple((name, (ROOT / name).stat().st_mtime_ns,
                  (ROOT / name).stat().st_size) for name in POLICY_FILES)


START_REVISION = runtime_revision()

def retry_state():
    try:
        return json.loads(RETRY_STATE.read_text())
    except FileNotFoundError:
        return {}

def batch_fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def cooling_down(path, state, now):
    entry = state.get(path.name, {})
    return (entry.get('until', 0) > now
            and entry.get('sha256') == batch_fingerprint(path))

def defer_batch(path, reason):
    # Only the archive worker writes this file while holding its worker lock.
    state = retry_state()
    now = time.time()
    state = {name: entry for name, entry in state.items() if entry.get('until', 0) > now}
    state[path.name] = dict(sha256=batch_fingerprint(path), until=now + 1800, reason=reason)
    tmp = RETRY_STATE.with_suffix('.tmp')
    tmp.write_text(json.dumps(state, indent=2) + '\n')
    tmp.replace(RETRY_STATE)

def read_lines(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []

def status(state, **details):
    row = dict(updated_at=datetime.now().astimezone().isoformat(), state=state, **details)
    tmp = STATUS.with_suffix('.tmp')
    tmp.write_text(json.dumps(row, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(STATUS)
    print(json.dumps(row, ensure_ascii=False), flush=True)

def run(script, *args, skipped=()):
    env=dict(os.environ,DDTP_SKIP_BATCHES=','.join(p.name for p in skipped))
    subprocess.run([PY, str(ROOT/script), *map(str, args)], cwd=ROOT, check=True,env=env)

def ready_batches(done, with_ranks=False):
    latest=done if isinstance(done,dict) else {name:{} for name in done}
    manifest=replacements()
    passes=load_passes()
    retry = retry_state()
    now = time.time()
    batches=[]
    for path in archive_batches(ROOT):
        if cooling_down(path, retry, now):
            continue
        if not path.with_name(path.stem+'-alla-granskningar.json').exists():
            continue
        checks=batch_checks(path)
        pending=[r for r in load_batch_rows(path)
                 if not semantic_hold(r) and not obsolete(r,path.name,manifest) and not already_done(r,latest,manifest)
                 and qa_row_ready(r,checks.get(r['package'])) and ready(r,passes)]
        if pending:
            batches.append((min(package_rank(r) for r in pending),path))
    return sorted(batches) if with_ranks else [path for _,path in sorted(batches)]

def remaining_batches(paths, latest):
    """Recheck cached batch candidates after each write without a full archive scan."""
    manifest=replacements()
    passes=load_passes()
    retry=retry_state()
    now=time.time()
    result=[]
    for path in paths:
        if cooling_down(path,retry,now):
            continue
        checks=batch_checks(path)
        pending=[r for r in load_batch_rows(path)
                 if not semantic_hold(r) and not obsolete(r,path.name,manifest) and not already_done(r,latest,manifest)
                 and qa_row_ready(r,checks.get(r['package'])) and ready(r,passes)]
        if pending:
            result.append((min(package_rank(r) for r in pending),path))
    return sorted(result)

def reconciliation_batch(attempt):
    """Find the exact reviewed revision; ambiguous matches must stop recovery."""
    matches=[]
    for path in archive_batches(ROOT):
        for row in json.loads(path.read_text()):
            if (row.get('package')==attempt.get('package')
                and row.get('source_sha256')==attempt.get('source_sha256')
                and candidate_sha(row)==attempt.get('candidate_sha256')):
                matches.append(path)
    return matches[0] if len(matches)==1 else None

def reconcile_attempts(latest):
    """Read back each interrupted write independently. Never replay a POST."""
    unresolved=[]
    for attempt in latest.values():
        if attempt.get('status')!='attempt_started':
            continue
        batch=reconciliation_batch(attempt)
        if batch is None:
            flag(attempt['package'],'reconciliation','Exact batch missing or ambiguous',
                 attempt.get('source_sha256'),attempt.get('candidate_sha256'))
            unresolved.append(attempt['package'])
            continue
        try:
            run('ddtp_reconcile_saved_format.py','--batch',batch,'--package',attempt['package'])
        except (subprocess.SubprocessError,OSError) as exc:
            if isinstance(exc,subprocess.CalledProcessError) and exc.returncode==75:
                network.record_failure()
                unresolved.append(attempt['package'])
                break
            print('Avstämning krävs',attempt['package'],str(exc)[:200],flush=True)
            flag(attempt['package'],'reconciliation',exc,
                 attempt.get('source_sha256'),attempt.get('candidate_sha256'))
            unresolved.append(attempt['package'])
    return unresolved

def main():
    with (ROOT/'.ddtp-archive-worker.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        backoff=network.waiting()
        if backoff:
            status('network_backoff',retry_after=backoff['retry_after'])
            return 0
        rows = read_lines(JOURNAL)
        latest={r['package']:r for r in rows}
        unresolved={name for name,r in latest.items() if r['status']=='attempt_started'}
        if unresolved:
            status('reconciling_interrupted_writes', packages=sorted(unresolved))
            remaining=reconcile_attempts(latest)
            if remaining:
                status('packages_requiring_reconciliation', packages=remaining)
            rows=read_lines(JOURNAL)
            backoff=network.waiting()
            if backoff:
                status('network_backoff',retry_after=backoff['retry_after'])
                return 0
        skipped=set()
        consecutive_stalls = 0
        cached_batches=None
        refreshed_at=0
        try:
            while True:
                if runtime_revision() != START_REVISION:
                    status('reloading_policy')
                    # The lock is close-on-exec. No submission child is
                    # running at this boundary.
                    os.execv(PY, [PY, str(Path(__file__).resolve()), *sys.argv[1:]])
                latest={r['package']:r for r in rows}
                if cached_batches is None or time.monotonic()-refreshed_at >= 120:
                    cached_batches=ready_batches(latest,with_ranks=True)
                    refreshed_at=time.monotonic()
                batches=[p for _,p in cached_batches if p not in skipped]
                if not batches:break
                batch=batches[0]
                status('submitting',batch=batch.name)
                # Reconsider priority after each small write window, even
                # when the source batch contains 500 reviewed drafts.
                try:
                    run('ddtp_submit_yeager_reviewed_archive.py','--batch',batch,'--limit',1,
                        '--selected-by-worker',skipped=skipped)
                except (subprocess.SubprocessError,OSError) as exc:
                    if isinstance(exc,subprocess.CalledProcessError) and exc.returncode==76:
                        skipped.add(batch)
                        status('priority_preempted',batch=batch.name)
                        rows=read_lines(JOURNAL)
                        # Repeated reselection without a write can indicate
                        # stale in-process policy after a code deployment.
                        consecutive_stalls += 1
                        if consecutive_stalls >= 3:
                            status('priority_reselection_deferred', batch=batch.name)
                            return 0
                        continue
                    if isinstance(exc,subprocess.CalledProcessError) and exc.returncode==75:
                        backoff=network.waiting() or network.record_failure()
                        status('network_backoff',retry_after=backoff['retry_after'],batch=batch.name)
                        return 0
                    skipped.add(batch)
                    defer_batch(batch, 'batch_needs_check')
                    status('batch_needs_check',batch=batch.name,error=str(exc)[:300])
                    rows=read_lines(JOURNAL)
                    consecutive_stalls += 1
                    if consecutive_stalls >= 3:
                        break
                    continue
                network.clear()
                updated=read_lines(JOURNAL)
                if len(updated)<=len(rows):
                    skipped.add(batch)
                    defer_batch(batch, 'batch_no_progress')
                    status('batch_no_progress',batch=batch.name)
                    consecutive_stalls += 1
                    if consecutive_stalls >= 3:
                        break
                    continue
                consecutive_stalls = 0
                previous_saved={r['package'] for r in rows if r['status']=='saved_verified'}
                rows=updated
                # Only this batch changed. Keep the other ranked candidates
                # until the next full refresh, which also discovers new drafts.
                cached_batches=[pair for pair in cached_batches if pair[1]!=batch]
                cached_batches.extend(remaining_batches([batch],{r['package']:r for r in rows}))
                cached_batches.sort()
                saved={r['package'] for r in updated if r['status']=='saved_verified'}
                exported={r['package'] for r in read_lines(ROOT/'.ddtp-live-review-malin/archive-saved.jsonl')}
                for name in sorted(saved-exported-previous_saved):
                    try:
                        run('ddtp_export_archive_submission_review.py','--verified-journal',
                            '--batch',batch,'--package',name)
                    except (subprocess.SubprocessError,OSError) as exc:
                        status('review_export_needs_check',package=name,error=str(exc)[:300])
        except Exception as exc:
            status('failed', error=str(exc))
            raise
        finally:
            saved = {r['package'] for r in read_lines(JOURNAL) if r['status'] == 'saved_verified'}
            exported = {r['package'] for r in read_lines(ROOT/'.ddtp-live-review-malin/archive-saved.jsonl')}
            if saved - exported:
                status('exporting_review_packets', count=len(saved - exported))
                try:run('ddtp_export_archive_submission_review.py','--verified-journal')
                except (subprocess.SubprocessError,OSError) as exc:
                    status('review_export_needs_check',error=str(exc)[:300])
            try:run('ddtp_refresh_local_status.py')
            except (subprocess.SubprocessError,OSError) as exc:
                status('local_status_needs_check',error=str(exc)[:300])
        status('idle',skipped_batches=[p.name for p in sorted(skipped)])
    return 0

if __name__ == '__main__':
    sys.exit(main())
