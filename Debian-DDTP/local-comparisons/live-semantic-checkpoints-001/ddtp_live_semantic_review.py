#!/usr/bin/env python3
"""Compare recent, hash-bound live DDTP snapshots locally. Never post votes."""
import argparse
import fcntl
import hashlib
import json
import os
import sqlite3
import time
from pathlib import Path

from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_model_account_review import compare, compare_group, segments, unsupported_script
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues as surface_issues

ROOT = Path(__file__).resolve().parent
VERSION = 'live-source-comparison-v1'

def eligible(row, report, package):
    if (row.get('package') != package or report.get('package') != package
        or not report.get('all_five_reports_current') or report.get('lint_errors')
        or sha(row['original_short'],row['original_long']) != report.get('source_sha256')
        or candidate_sha(row) != report.get('candidate_sha256')
        or not all(row.get(k,'').strip() for k in ('original_short','original_long','candidate_short','candidate_long'))
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(row['original_short']+' '+row['original_long'])
        or structure_issues(row['original_long'],row['candidate_long'])
        or surface_issues(row)
        or len(row['original_long'])+len(row['candidate_long']) > 5000):
        return False
    return True

def candidates(audit, results, root=ROOT, now=None, excluded=None):
    now = time.time() if now is None else now
    query = """SELECT a.package,a.revision,a.checked,a.data,q.report FROM audit a
        JOIN qa q ON a.revision=q.revision
        WHERE a.checked >= ?
        ORDER BY CAST(json_extract(a.data,'$.popcon_rank') AS INTEGER),a.package"""
    cache = {}
    for name, revision, checked, raw, report_path in audit.execute(query,(now-86400,)):
        if results.execute('SELECT 1 FROM comparisons WHERE version=? AND revision=?',
                           (VERSION,revision)).fetchone():
            continue
        failure = results.execute('SELECT retry FROM failures WHERE revision=?',(revision,)).fetchone()
        if failure and failure[0] > now:
            continue
        try:
            path = Path(report_path).resolve()
            if not path.is_relative_to((root/'.ddtp-live-review-qa').resolve()):
                continue
            if path not in cache:
                report = json.loads(path.read_text())
                batch = path.with_name(report['batch'])
                if batch.parent != path.parent or hashlib.sha256(batch.read_bytes()).hexdigest() != report['batch_sha256']:
                    cache[path] = {}
                else:
                    cache[path] = {r['package']:r for r in report['rows']}
            check = cache[path].get(name)
            row = json.loads(raw)
            if excluded and (name, sha(row['original_short'],row['original_long']),
                             candidate_sha(row)) in excluded:
                continue
            if check and eligible(row,check,name):
                yield revision, checked, row, check
        except (OSError,ValueError,KeyError,TypeError):
            continue

def groups(jobs):
    """Bound grouped prompts by segment count and text size."""
    group=[]
    count=size=0
    for job in jobs:
        pairs=segments(job[2])
        n=len(pairs)
        length=sum(len(a)+len(b) for a,b in pairs)
        if group and (count+n>10 or size+length>5000):
            yield group
            group=[];count=size=0
        group.append(job);count+=n;size+=length
    if group:yield group

def compare_batch(jobs,account):
    requests=[(checked,(account,row['package'],sha(row['original_short'],row['original_long']),
                        candidate_sha(row)),row) for _,checked,row,_ in jobs]
    try:
        replies=compare_group(requests)
        return {key[1]:value for key,value in replies.items()}
    except (ValueError,KeyError,TypeError):
        # A malformed grouped response must not be treated as a pass.
        return {row['package']:compare(row,account) for _,_,row,_ in jobs}

def complete_equivalent(row, verdicts):
    """Never promote empty or partial model output to semantic equivalence."""
    pairs=segments(row)
    return bool(pairs and isinstance(verdicts,list) and len(verdicts)==len(pairs)
                and all(isinstance(v,dict) and v.get('index')==i
                        and v.get('verdict')=='equivalent'
                        and isinstance(v.get('reason'),str) and v['reason'].strip()
                        and not unsupported_script(v['reason'],*pairs[i])
                        for i,v in enumerate(verdicts)))

def checkpointed_pass(results, group, account):
    """Reuse only a complete pass for the same exact source and candidate."""
    found, pending = {}, []
    for job in group:
        revision, _, row, _ = job
        source, candidate = sha(row['original_short'],row['original_long']), candidate_sha(row)
        cached = results.execute('SELECT source,candidate,data FROM passes '
            'WHERE version=? AND revision=? AND account=?',(VERSION,revision,account)).fetchone()
        if cached and cached[:2] == (source,candidate):
            found[row['package']] = json.loads(cached[2])
        else:
            pending.append(job)
    if pending:
        fresh = compare_batch(pending,account)
        with results:
            for revision, _, row, _ in pending:
                verdicts = fresh[row['package']]
                results.execute('INSERT OR REPLACE INTO passes VALUES (?,?,?,?,?,?,?)',
                    (VERSION,revision,account,sha(row['original_short'],row['original_long']),
                     candidate_sha(row),json.dumps(verdicts,ensure_ascii=False),time.time()))
                found[row['package']] = verdicts
    return found

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit',type=int,default=3)
    args=parser.parse_args()
    if not 1 <= args.limit <= 20: parser.error('limit must be 1..20')
    with (ROOT/'.ddtp-live-semantic.lock').open('a') as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return
        audit=sqlite3.connect(f'file:{ROOT}/.ddtp-live-review-audit.sqlite3?mode=ro',uri=True)
        results=sqlite3.connect(ROOT/'.ddtp-live-semantic.sqlite3')
        results.executescript("""CREATE TABLE IF NOT EXISTS comparisons (
            version TEXT,revision TEXT,package TEXT,checked REAL,verdict TEXT,evidence TEXT,
            PRIMARY KEY(version,revision));
            CREATE TABLE IF NOT EXISTS failures (revision TEXT PRIMARY KEY,retry REAL);
            CREATE TABLE IF NOT EXISTS passes (
              version TEXT,revision TEXT,account TEXT,source TEXT,candidate TEXT,
              data TEXT,checked REAL,PRIMARY KEY(version,revision,account));""")
        # Include locally authored revisions in read-only QA too. A model
        # comparison is advisory and never creates an account review receipt.
        from ddtp_package_flags import blocked_revisions
        excluded = blocked_revisions()
        jobs=[]
        for job in candidates(audit,results,excluded=excluded):
            jobs.append(job)
            if len(jobs)>=args.limit: break
        # Reuse only full local comparisons of this exact text. The current
        # live snapshot and five-tool QA were already checked by candidates().
        from ddtp_live_advisory_reuse import build_index, reuse
        prior=build_index(ROOT,results) if jobs else {}
        pending=[]
        for revision,checked,row,qa in jobs:
            reused=reuse(row,prior)
            if not reused:
                pending.append((revision,checked,row,qa))
                continue
            evidence=dict(version=VERSION,revision=revision,audited_at=checked,
                checked_at=time.time(),model='qwen3-local',method='exact local two-pass reuse',
                source_sha256=sha(row['original_short'],row['original_long']),
                candidate_sha256=candidate_sha(row),snapshot=row,qa=qa,
                verdict='equivalent',ddtss_action=False,**reused)
            with results:
                results.execute('INSERT OR IGNORE INTO comparisons VALUES (?,?,?,?,?,?)',
                    (VERSION,revision,row['package'],time.time(),'equivalent',
                     json.dumps(evidence,ensure_ascii=False)))
                results.execute('DELETE FROM failures WHERE revision=?',(revision,))
            print(row['package'],'local advisory reused',flush=True)
        for group in groups(pending):
            try:
                first_pass=checkpointed_pass(results,group,'yeager')
                second_pass=checkpointed_pass(results,group,'malin')
            except Exception as exc:
                # A failed group is deferred, never silently accepted.
                from ddtp_model_http import transient_model_error
                delay = 120 if transient_model_error(exc) else 3600
                with results:
                    for revision,_,row,_ in group:
                        results.execute('INSERT OR REPLACE INTO failures VALUES (?,?)',
                                        (revision,time.time()+delay))
                        print(row['package'],'comparison deferred',flush=True)
                continue
            for revision,checked,row,qa in group:
                first=first_pass[row['package']];second=second_pass[row['package']]
                verdict=('equivalent' if complete_equivalent(row,first)
                         and complete_equivalent(row,second) else 'needs_check')
                evidence=dict(version=VERSION,revision=revision,audited_at=checked,
                    checked_at=time.time(),model='qwen3-local',method='two local model prompts',
                    source_sha256=sha(row['original_short'],row['original_long']),
                    candidate_sha256=candidate_sha(row),snapshot=row,qa=qa,first=first,second=second,
                    verdict=verdict,ddtss_action=False)
                with results:
                    results.execute('INSERT OR IGNORE INTO comparisons VALUES (?,?,?,?,?,?)',
                        (VERSION,revision,row['package'],time.time(),verdict,json.dumps(evidence,ensure_ascii=False)))
                    results.execute('DELETE FROM failures WHERE revision=?',(revision,))
                print(row['package'],verdict,flush=True)
        results.close()
        audit.close()

if __name__=='__main__':
    # Allow the service to choose its scheduling priority explicitly.
    os.environ.setdefault('DDTP_MODEL_PRIORITY','background')
    main()
