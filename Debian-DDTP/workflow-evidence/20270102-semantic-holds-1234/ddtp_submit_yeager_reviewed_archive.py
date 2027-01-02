#!/usr/bin/env python3
"""Submit the explicitly linguistically reviewed archive batch as Yeager."""
import argparse
import fcntl
import hashlib
import json
import os
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc
from ddtp_send_parallel import (validate, verify_description, published_in_swedish,
                                submit_new, normalized, digest, append, FetchConflict, FetchUnavailable, FetchPending, source_form_matches)
from ddtp_advisory_triage import triage
from ddtp_fetch_retry_gate import retry_allowed, revised_retry_allowed
from ddtp_fetch_conflict_budget import retry_budget_available
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_revision_selection import replacements,obsolete,already_done
from ddtp_batch_qa import qa_row_ready
from ddtp_server_format import format_equivalent
from ddtp_package_flags import flag,load_batch_rows
from ddtp_submission_readiness import ready, ready_rows
from ddtp_popcon_rank import package_rank
from ddtp_account_language_pass import load_passes
import ddtp_network_backoff as network
from ddtp_semantic_hold import semantic_hold

ROOT=Path(__file__).resolve().parent
JOURNAL=ROOT/'DDTP-archive-yeager-submissions.jsonl'

def source_hold(row, holds):
    """Return a hold only for the exact source revision investigated."""
    hold=holds.get(row['package'],{})
    return hold if hold.get('source_sha256')==row.get('source_sha256') and hold.get('reason') else None

def pending_rows(rows,done,limit):
    return sorted((r for r in rows if r['package'] not in done),
                  key=lambda r:(package_rank(r),r['package']))[:limit]

def priority_window(rows, done, limit, other_ranks):
    """Stop before a higher-priority pending row in another batch."""
    ceiling=min(other_ranks,default=2147483647)
    return [r for r in pending_rows(rows,done,limit)
            if package_rank(r)<=ceiling]

def priority_preempted(window, rows, done, other_ranks):
    remaining = pending_rows(rows, done, 1)
    return bool(not window and other_ranks and remaining
                and package_rank(remaining[0]) > min(other_ranks))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch",type=Path,required=True)
    parser.add_argument("--limit",type=int,default=500)
    parser.add_argument("--selected-by-worker",action="store_true",help="Process one globally ranked worker selection")
    parser.add_argument("--retry-conflict",help="Retry one expired, recorded fetch conflict")
    args=parser.parse_args()
    if not 1<=args.limit<=500:parser.error("limit must be 1..500")
    if args.selected_by_worker and (args.limit!=1 or args.retry_conflict):
        parser.error("Worker selection requires a single ordinary submission")
    BATCH=args.batch.resolve()
    if BATCH.parent!=ROOT or not __import__("re").fullmatch(r"DDTP-archive-yeager-reviewed-\d{3,6}\.json",BATCH.name):
        raise ValueError("Invalid batch path")
    raw=BATCH.read_bytes()
    qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA')
    checks={r['package']:r for r in qa['rows']}
    rows=load_batch_rows(BATCH)
    with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        # Refresh the snapshot and its QA under the shared lock. A reviewer
        # may have replaced or quarantined the batch while we were waiting.
        current=BATCH.read_bytes()
        if current!=raw:
            raw=current
            qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
            if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():
                raise ValueError('Stale QA after waiting for submission lock')
            checks={r['package']:r for r in qa['rows']}
        # A reviewer may have quarantined a revision while this process waited.
        rows=load_batch_rows(BATCH)
        history=list(map(json.loads,JOURNAL.read_text().splitlines())) if JOURNAL.exists() else []
        latest={r['package']:r for r in history}
        manifest=replacements()
        rows=[r for r in rows if not obsolete(r,BATCH.name,manifest)]
        done={name for name in latest if all(already_done(r,latest,manifest)
              for r in rows if r['package']==name)}
        if args.retry_conflict:
            previous=latest.get(args.retry_conflict,{})
            row=next((r for r in rows if r['package']==args.retry_conflict),None)
            if row and not retry_budget_available(history,row):
                raise ValueError('Repeated fetch refusals require source or server reconciliation')
            if not (retry_allowed(row,previous,time.time()) or
                    revised_retry_allowed(row,previous,time.time(),manifest.get(args.retry_conflict,{}))):
                raise ValueError('Retry not authorized')
            rows=[row]
            done.discard(args.retry_conflict)
        passes=load_passes()
        rows=[r for r in ready_rows(rows,passes)
              if qa_row_ready(r,checks.get(r['package']))]
        if args.retry_conflict and not rows:
            raise ValueError('Separate Axel and Alma comparisons required')
        dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
        client=dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise RuntimeError('Verified Yeager session required')
        holds_path=ROOT/'DDTP-source-holds.json'
        holds=json.loads(holds_path.read_text()) if holds_path.exists() else {}
        # A batch may span thousands of Popcon ranks. Stop this write window
        # before another reviewed batch's higher-priority pending package.
        # The worker will then select the next batch without losing pacing.
        from ddtp_archive_submit_worker import ready_batches
        other_ranks=[]
        skipped=set(filter(None,os.environ.get('DDTP_SKIP_BATCHES','').split(',')))
        # An explicit, single-row retry already selects its exact revision.
        # Avoid scanning every batch while holding the shared writer lock.
        for other in (() if args.retry_conflict or args.selected_by_worker else ready_batches(latest)):
            if other==BATCH or other.name in skipped:
                continue
            other_rows=load_batch_rows(other)
            other_ranks.extend(package_rank(x)
                for x in other_rows
                if not semantic_hold(x) and not obsolete(x,other.name,manifest)
                and ready(x,passes)
                and not already_done(x,latest,manifest))
        window=priority_window(rows,done,args.limit,other_ranks)
        # An explicitly requested conflict retry remains scoped to its row.
        if args.retry_conflict and not window:
            window=pending_rows(rows,done,args.limit)
        if not args.selected_by_worker and priority_preempted(window, rows, done, other_ranks):
            print('Priority changed; reselect batch', BATCH.name, flush=True)
            raise SystemExit(76)
        for r in window:
            # Yield the shared submission lock between packages so owner
            # corrections and other writers can proceed. Revalidate under the
            # lock before any network write.
            fcntl.flock(lock,fcntl.LOCK_UN)
            # Give another waiting submission worker a chance to acquire the
            # lock before this batch resumes.
            time.sleep(1)
            fcntl.flock(lock,fcntl.LOCK_EX)
            if BATCH.read_bytes()!=raw:
                raise RuntimeError('Batch changed while waiting for submission lock')
            name=r['package']
            history=list(map(json.loads,JOURNAL.read_text().splitlines())) if JOURNAL.exists() else []
            latest={x['package']:x for x in history}
            manifest=replacements()
            fresh={x['package']:x for x in load_batch_rows(BATCH)}
            if (name not in fresh or fresh[name]!=r or obsolete(r,BATCH.name,manifest)
                or not ready(r,load_passes())):
                print(name,'revision no longer ready',flush=True)
                continue
            if already_done(r,latest,manifest):
                previous=latest.get(name,{})
                if not (args.retry_conflict==name and
                        (retry_allowed(r,previous,time.time()) or
                         revised_retry_allowed(r,previous,time.time(),manifest.get(name,{})))):
                    print(name,'already handled',flush=True)
                    continue
            holds=json.loads(holds_path.read_text()) if holds_path.exists() else {}
            write_started=False
            desc=None
            try:
                reason = semantic_hold(r)
                if reason:
                    flag(name, 'submit_semantic', reason, r['source_sha256'], digest(
                        r['candidate_short'], r['candidate_long']))
                    append(JOURNAL, dict(package=name, status='semantic_needs_check',
                        source_sha256=r['source_sha256'],
                        candidate_sha256=digest(r['candidate_short'], r['candidate_long'])))
                    continue
                validate(r)
                from ddtp_surface_language import issues as surface_issues
                language = surface_issues(r)
                if language:
                    flag(name,'submit_language','; '.join(language),r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='language_needs_check',
                        source_sha256=r['source_sha256'],candidate_sha256=digest(
                            r['candidate_short'],r['candidate_long']),issues=language))
                    print(name,'language_needs_check',flush=True)
                    continue
                if requires_scope_review(r['original_short'],r['original_long']):
                    flag(name,'submit_scope','Description requires scope review',r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='scope_needs_check',
                        source_sha256=r['source_sha256'],candidate_sha256=digest(
                            r['candidate_short'],r['candidate_long'])))
                    print(name,'scope_needs_check',flush=True)
                    continue
                structure=structure_issues(r['original_long'],r['candidate_long'])
                if structure:
                    flag(name,'submit_structure',structure,r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='structure_needs_check',
                        source_sha256=r['source_sha256'],candidate_sha256=digest(
                            r['candidate_short'],r['candidate_long']),issues=structure))
                    print(name,'structure_needs_check',flush=True)
                    continue
                hold=source_hold(r,holds)
                if hold:
                    flag(name,'submit_source',hold['reason'],r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='source_needs_check',
                        source_sha256=r['source_sha256'],reason=hold['reason']))
                    print(name,'source_needs_check',flush=True)
                    continue
                q=checks[name]
                validate(r)
                issues=triage(r)['issues']
                from ddtp_advisory_triage import valid_review_exception
                reviewed_exception=valid_review_exception(r,r.get('triage_exception',{}))
                # Older immutable batches embedded the decision without a
                # source hash. The current batch QA binds the entire row.
                inline=r.get('triage_exception',{})
                if (issues and inline and 'source_sha256' not in inline
                    and inline.get('issues')==issues
                    and inline.get('candidate_sha256')==digest(r['candidate_short'],r['candidate_long'])
                    and inline.get('note')):
                    reviewed_exception=True
                if (r.get('review_stage')!='yeager_local' or not r.get('review_note')
                    or q['candidate_sha256']!=digest(r['candidate_short'],r['candidate_long'])
                    or q['source_sha256']!=r['source_sha256'] or not q['all_five_reports_current']
                    or q['lint_errors'] or (issues and not reviewed_exception)):
                    raise ValueError('Review gate: '+name)
                try:
                    from ddtp_preflight_cache import get as cached_preflight
                    cached=cached_preflight(r)
                    desc,published=(cached if cached is not None else
                                    verify_description(r,delay=4,with_publication=True))
                except RuntimeError as exc:
                    if 'no active Forky description matches source and ID' not in str(exc):
                        raise
                    append(JOURNAL,dict(package=name,status='source_needs_check',
                                        source_sha256=r['source_sha256'],
                                        candidate_sha256=digest(r['candidate_short'],r['candidate_long'])))
                    flag(name,'submit_source',exc,r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    print(name,'source_needs_check',flush=True)
                    continue
                if published:
                    append(JOURNAL,dict(package=name,status='already_published',description_id=desc))
                    continue
                time.sleep(4)
                pending={x['package'] for x in client.get_package_statuses()['pending_review']}
                if name in pending:
                    flag(name,'submit_existing','Package already in review queue',r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='needs_check_existing',description_id=desc))
                    continue
                write_started=True
                append(JOURNAL,dict(package=name,status='attempt_started',description_id=desc,timestamp=time.time(),
                                    source_sha256=r['source_sha256'],
                                    candidate_sha256=digest(r['candidate_short'],r['candidate_long'])))
                try:
                    submit_new(client,r,desc)
                except FetchPending as exc:
                    # The server is still fetching. No translation POST was sent.
                    flag(name,'submit_fetch_pending',exc,r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='package_needs_check',
                        description_id=desc,source_sha256=r['source_sha256'],
                        candidate_sha256=digest(r['candidate_short'],r['candidate_long']),
                        reason=str(exc),timestamp=time.time()))
                    print(name,'fetch_pending; continuing',flush=True)
                    continue
                except FetchUnavailable as exc:
                    # The fetch failed before the translation POST. Do not
                    # classify this as an uncertain translation write.
                    append(JOURNAL,dict(package=name,status='package_needs_check',
                        description_id=None,source_sha256=r['source_sha256'],
                        candidate_sha256=digest(r['candidate_short'],r['candidate_long']),
                        reason=str(exc),timestamp=time.time()))
                    network.record_failure()
                    raise SystemExit(75)
                except FetchConflict as exc:
                    flag(name,'submit_conflict',exc,r['source_sha256'],
                         digest(r['candidate_short'],r['candidate_long']))
                    append(JOURNAL,dict(package=name,status='needs_check_existing',
                        description_id=desc,source_sha256=r['source_sha256'],
                        candidate_sha256=digest(r['candidate_short'],r['candidate_long']),
                        reason='fetch_conflict',timestamp=time.time()))
                    print(name,'fetch_conflict',flush=True)
                    continue
                time.sleep(2)
                page=client.get_review_page(name)
                if (page['owner']!='yeager'
                    or not source_form_matches(page['short_orig'],r['original_short'])
                    or not source_form_matches(page['long_orig'],r['original_long'])
                    or not format_equivalent(page['short_trans'],page['long_trans'],
                                             r['candidate_short'],r['candidate_long'])):
                    raise RuntimeError(name+': saved revision requires reconciliation')
                append(JOURNAL,dict(package=name,status='saved_verified',description_id=desc,timestamp=time.time(),
                                    source_sha256=r['source_sha256'],
                                    candidate_sha256=digest(r['candidate_short'],r['candidate_long']),
                                    live_candidate_sha256=digest(page['short_trans'],page['long_trans'])))
                print(name,'saved_verified',flush=True)
                # The shared write gate spaces subsequent writes across accounts.
            except Exception as exc:
                # A POST may have reached DDTSS. Keep that state for read-only
                # reconciliation and never replay it automatically.
                state='attempt_started' if write_started else 'package_needs_check'
                append(JOURNAL,dict(package=name,status=state,
                    source_sha256=r.get('source_sha256'),
                    candidate_sha256=digest(r.get('candidate_short',''),r.get('candidate_long','')),
                    description_id=locals().get('desc') if write_started else None,
                    reason=str(exc)[:300],timestamp=time.time()))
                print(name,state,str(exc)[:200],flush=True)
                if network.transport_error(exc):
                    network.record_failure()
                    raise SystemExit(75)
                flag(name,'submit',exc,r.get('source_sha256'),
                     digest(r.get('candidate_short',''),r.get('candidate_long','')))
                time.sleep(8)

if __name__=='__main__':
    if network.waiting():
        raise SystemExit(75)
    try:
        main()
    except Exception as exc:
        if network.transport_error(exc):
            network.record_failure()
            print('Transport failure; deferring batch:',str(exc)[:160],flush=True)
            raise SystemExit(75)
        raise

