"""Shared, conservative rate limit for all DDTSS writers on this machine."""

import fcntl
import json
import os
import time
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path

STATE = Path.home() / ".local" / "state" / "ddtp-sv" / "last-write"
_review_package = ContextVar("attested_review_package", default=None)
_human_decision = ContextVar("attested_human_decision", default=None)
_documented_decision = ContextVar("documented_assistant_decision", default=None)


def human_review_authorized(package, account, source_sha256, candidate_sha256):
    decision = _human_decision.get() or {}
    return (decision.get("package") == package
            and decision.get("reviewer") == account
            and decision.get("source_sha256") == source_sha256
            and decision.get("candidate_sha256") == candidate_sha256)


@contextmanager
def attested_review_authorization(package, *, human_decision=None):
    """Permit only an explicitly imported, self-attested reviewer decision."""
    if (not isinstance(human_decision, dict)
            or human_decision.get("attested") is not True
            or human_decision.get("package") != package
            or human_decision.get("reviewer") not in ("malin", "axel", "alma")
            or not human_decision.get("packet_sha256")
            or not human_decision.get("source_sha256")
            or not human_decision.get("candidate_sha256")):
        raise PermissionError("Human reviewer self-attestation required")
    token = _review_package.set(package)
    decision_token = _human_decision.set(human_decision)
    try:
        yield
    finally:
        _human_decision.reset(decision_token)
        _review_package.reset(token)


@contextmanager
def documented_local_agent_review(item, entry):
    """Authorize a Malin-session review only from exact local comparison evidence."""
    from ddtp_agent_review_evidence import verified_pass
    from ddtp_import_compared_drafts import local_evidence
    from ddtp_queue_correct_worker import candidate_sha, sha
    from ddtp_package_flags import blocked_revisions
    name = item['package']
    source, candidate = item['source_sha256'], candidate_sha(item)
    if (sha(item['original_short'], item['original_long']) != source
        or (entry.get('package'), entry.get('source_sha256'), entry.get('candidate_sha256'))
            != (name, source, candidate)
        or not local_evidence(item, source, candidate)
        or not verified_pass(entry)
        or (name, source, candidate) in blocked_revisions()):
        raise PermissionError('Exact separate local review evidence required')
    token = _review_package.set(name)
    decision_token = _documented_decision.set(dict(package=name, account='malin',
        source_sha256=source, candidate_sha256=candidate))
    try:
        yield
    finally:
        _documented_decision.reset(decision_token)
        _review_package.reset(token)


@contextmanager
def documented_assistant_review(package, account, source_sha256, candidate_sha256, item=None):
    """Authorize a separately documented assistant comparison without a human attestation."""
    if account != 'malin':
        raise PermissionError('This review path is limited to the separate Malin check')
    if item is not None:
        from ddtp_queue_correct_worker import sha, candidate_sha as digest_candidate
        if (item.get('package') != package or item.get('source_sha256') != source_sha256
            or sha(item['original_short'], item['original_long']) != source_sha256
            or digest_candidate(item) != candidate_sha256):
            raise PermissionError('Revision identity differs')
    root = Path(__file__).resolve().parent
    log = root/'DDTP-postsave-malin-assistant-checks.jsonl'
    matches = []
    for line in log.read_text().splitlines():
        row = json.loads(line)
        if (row.get('package'), row.get('source_sha256'), row.get('candidate_sha256')) == (
                package, source_sha256, candidate_sha256):
            matches.append(row)
    if not (documented_comparison_valid(matches, account)
            or documented_model_comparison_valid(matches, account, item)):
        raise PermissionError('A documented source comparison is required')
    from ddtp_package_flags import blocked_revisions
    if (package, source_sha256, candidate_sha256) in blocked_revisions():
        raise PermissionError('Revision is held for review')
    token = _review_package.set(package)
    decision_token = _documented_decision.set(dict(package=package, account=account,
        source_sha256=source_sha256, candidate_sha256=candidate_sha256))
    try:
        yield
    finally:
        _documented_decision.reset(decision_token)
        _review_package.reset(token)


def documented_comparison_valid(matches, account):
    """Journal appends can finish out of order when model and manual reads overlap."""
    manual = [r for r in matches if r.get('method') == 'assistant_manual_source_comparison'
              and r.get('account_session') == account]
    latest = max(manual, key=lambda r: r.get('timestamp', 0), default={})
    later_hold = any(r.get('status') == 'needs_check' and
                     r.get('timestamp', 0) > latest.get('timestamp', 0) for r in matches)
    return bool(latest and latest.get('status') == 'equivalent'
                and latest.get('note') and not later_hold)



@contextmanager
def documented_additional_assistant_review(package, account, source_sha256, candidate_sha256, item=None):
    """Authorize a separately documented, ordered assistant check on an authorized account."""
    from ddtp_account_language_pass import load_passes, account_pass
    from ddtp_package_flags import blocked_revisions
    if account not in ('axel', 'alma'):
        raise PermissionError('Additional account required')
    item = item or dict(package=package, source_sha256=source_sha256)
    if item.get('package') != package or item.get('source_sha256') != source_sha256:
        raise PermissionError('Source identity differs')
    decision = account_pass(load_passes(), account, item, candidate_sha256)
    if not decision or decision.get('method') not in (
            'assistant_separate_source_comparison', 'local_model_source_comparison'):
        raise PermissionError('Separate documented assistant comparison required')
    if decision.get('method') == 'local_model_source_comparison' and 'original_long' not in item:
        raise PermissionError('Full source required to validate model segment coverage')
    if (package, source_sha256, candidate_sha256) in blocked_revisions():
        raise PermissionError('Revision is held for review')
    previous = 'malin' if account == 'axel' else 'axel'
    root = Path(__file__).resolve().parent
    path = (root/'DDTP-documented-malin-reviews.jsonl' if previous == 'malin'
            else root/'DDTP-assistent-ordered-reviews-001.jsonl')
    rows = [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
    expected = 0 if previous == 'malin' else 1
    def previous_valid(r):
        counts = (r.get('review_count_before') == expected
                  and r.get('review_count_after') == expected + 1)
        observed = (r.get('verified_existing_review') is True
                    and type(r.get('observed_review_count')) is int
                    and r['observed_review_count'] >= expected + 1)
        return (r.get('package') == package and r.get('account') == previous
               and r.get('source_sha256') == source_sha256
               and r.get('candidate_sha256') == candidate_sha256
               and r.get('status') == 'reviewed' and r.get('owner') == 'yeager'
               and (counts or observed)
               and r.get('timestamp', float('inf')) <= decision['compared_at'])
    if not any(previous_valid(r) for r in rows):
        # The worker also consumes the validated historical receipt journals.
        # Apply the same exact identity, account, count and time checks here.
        from ddtp_verified_completion import receipts
        rows.extend(receipts(root))
    if not any(previous_valid(r) for r in rows):
        from ddtp_observed_pending import observed_reviews
        rows.extend(observed_reviews(root))
    if not any(previous_valid(r) for r in rows):
        raise PermissionError('Previous ordered review receipt required before comparison')
    token = _review_package.set(package)
    decision_token = _documented_decision.set(dict(package=package, account=account,
        source_sha256=source_sha256, candidate_sha256=candidate_sha256))
    try:
        yield
    finally:
        _documented_decision.reset(decision_token)
        _review_package.reset(token)


def documented_model_comparison_valid(matches, account, item):
    """Require full, exact segment coverage and no later hold for a local model pass."""
    if not item or account != 'malin':
        return False
    from ddtp_model_account_review import segments, unsupported_script
    try:
        pairs = segments(item)
        expected = len(pairs)
    except (ValueError, KeyError):
        return False
    candidates = [r for r in matches if r.get('method') == 'local_model_source_comparison'
                  and r.get('account_session') == account]
    latest = max(candidates, key=lambda r: r.get('timestamp', 0), default={})
    stamp = latest.get('timestamp', 0)
    parts = latest.get('segments')
    return bool(latest.get('status') == 'passed' and latest.get('model') == 'qwen3-local'
                and isinstance(parts, list) and len(parts) == expected
                and all(p.get('index') == i and p.get('verdict') == 'equivalent'
                        and isinstance(p.get('reason'), str) and p['reason'].strip()
                        and not unsupported_script(p['reason'], *pairs[i])
                        for i, p in enumerate(parts))
                and not any(r.get('status') == 'needs_check' and r.get('timestamp', 0) > stamp
                            for r in matches))


def policy_interval():
    try:
        value=float(json.loads(STATE.with_name("write-policy.json").read_text())["min_interval"])
        return value if 5 <= value <= 60 else 10.0
    except (OSError, ValueError, KeyError, TypeError):
        return 10.0


@contextmanager
def write_gate(min_interval=None):
    """Hold a cross-process lock through one POST and reserve the next slot."""
    min_interval = policy_interval() if min_interval is None else float(min_interval)
    if min_interval < 5:
        raise ValueError("DDTSS writes require at least five seconds spacing")
    STATE.parent.mkdir(parents=True, exist_ok=True)
    with STATE.open("a+") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        handle.seek(0)
        try:
            last = float(handle.read().strip())
        except ValueError:
            last = 0.0
        try:
            cooldown = float(STATE.with_name("write-cooldown-until").read_text())
        except (OSError, ValueError):
            cooldown = 0.0
        wait = max(last + min_interval, cooldown) - time.time()
        if wait > 0:
            time.sleep(wait)
        try:
            yield
        finally:
            handle.seek(0)
            handle.truncate()
            handle.write(str(time.time()))
            handle.flush()
            os.fsync(handle.fileno())
            fcntl.flock(handle, fcntl.LOCK_UN)


def paced_write(action, *args, min_interval=None, **kwargs):
    with write_gate(min_interval=min_interval):
        try:
            result = action(*args, **kwargs)
        except Exception:
            # A failed write may have reached the server. Never retry here.
            STATE.with_name("write-cooldown-until").write_text(str(time.time() + 120))
            raise
        if isinstance(result, tuple) and result and isinstance(result[0], int):
            body = result[1] if len(result) > 1 and isinstance(result[1], str) else ""
            if (result[0] == 429 or result[0] >= 500
                    or "locked, sorry" in body.lower()
                    or "temporarily unavailable" in body.lower()):
                STATE.with_name("write-cooldown-until").write_text(str(time.time() + 120))
        return result


def paced_submit_review(client, *args, before_write=None, review_identity=None, **kwargs):
    """Keep queue reads outside the global write lock."""
    action = kwargs.get("action", args[1] if len(args) > 1 else "accept")
    if action != "changes" and (not args or _review_package.get() != args[0]):
        raise PermissionError("Independent reviewer decision required")
    if action != "changes":
        decision = _human_decision.get() or {}
        human_ok = (decision.get("attested") is True and args
                    and decision.get("package") == args[0])
        documented = _documented_decision.get() or {}
        documented_ok = (bool(args) and documented.get("package") == args[0]
                         and documented.get("account") in ("malin", "axel", "alma")
                         and review_identity == (documented.get("account"),
                             documented.get("source_sha256"), documented.get("candidate_sha256"))
                         and bool(documented.get("source_sha256"))
                         and bool(documented.get("candidate_sha256"))
                         and before_write is not None
                         and bool(kwargs.get("comment")))
        if not human_ok and not documented_ok:
            raise PermissionError("Matching documented review and live recheck required")
    def request_write(*request_args, **request_kwargs):
        def checked_request():
            if before_write is not None:
                before_write()
            return client._request(*request_args, **request_kwargs)
        return paced_write(checked_request)
    return client.submit_review(*args, request_write=request_write, **kwargs)
