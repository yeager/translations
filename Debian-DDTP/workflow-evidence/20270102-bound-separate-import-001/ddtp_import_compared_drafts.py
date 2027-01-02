#!/usr/bin/env python3
"""Reuse hash-bound local source comparisons before a separate model pass."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha

ROOT = Path(__file__).resolve().parent
TOOLS = ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local_evidence(item, source, candidate, root=ROOT):
    """Return evidence only for an exact, previously compared and QA-checked draft."""
    name = item['package']
    if (sha(item['original_short'],item['original_long']) != source
        or candidate_sha(item) != candidate
        or hashlib.md5((item['original_short']+'\n'+item['original_long']+'\n').encode()).hexdigest()
            != item.get('description_md5')):
        return None
    filename = item.get('local_comparison_report')
    if not filename or Path(filename).name != filename:
        return None
    try:
        report_path = root/filename
        if digest(report_path) != item.get('local_comparison_sha256'):
            return None
        report = json.loads(report_path.read_text())
        if not report.get('signed_source_verified'):
            return None
        batch_name = report['batch']
        if Path(batch_name).name != batch_name:
            return None
        batch = root/batch_name
        qa_path = batch.with_name(batch.stem+'-alla-granskningar.json')
        if digest(batch) != report['batch_sha256'] or digest(qa_path) != report['qa_sha256']:
            return None
        qa = json.loads(qa_path.read_text())
        if qa['batch_sha256'] != report['batch_sha256']:
            return None
        check = next(r for r in qa['rows'] if r['package'] == name)
        finding = next(r for r in report['rows'] if r['package'] == name)
        if (check.get('source_sha256') != source or check.get('candidate_sha256') != candidate
            or not check.get('all_five_reports_current')
            or not all(check.get('tools_current', {}).get(t) for t in TOOLS)
            or check.get('lint_errors') or check.get('lint_warnings')
            or finding.get('source_sha256') != source or finding.get('candidate_sha256') != candidate
            or finding.get('finding') != 'semantically_equivalent'
            or not isinstance(finding.get('note'), str) or not finding['note'].strip()):
            return None
        return dict(package=name,source_sha256=source,candidate_sha256=candidate,item=item,
                    status='local_assistant_compared',protocol=None,independent_account_review=False,
                    manual_note=finding['note'],compared_at=report['timestamp'],
                    local_comparison_report_sha256=digest(report_path))
    except (OSError,ValueError,KeyError,StopIteration,TypeError):
        return None


def import_compared(db, index, limit=100, *, only_bound=False):
    from ddtp_send_parallel import validate
    from ddtp_content_scope import requires_scope_review
    from ddtp_local_translate import RISK
    from ddtp_structure_gate import structure_issues
    from ddtp_advisory_triage import triage
    from ddtp_workbench_semantic_stage import source_held, revision_blocked, blocked_revisions
    count=0
    blocked=blocked_revisions()
    rows=db.execute("""SELECT package,source,candidate,item,status FROM jobs
        WHERE status IN ('model_pending','qa_pending') AND json_valid(item)
          AND json_type(item,'$.local_comparison_report')='text'
        ORDER BY rank,package""").fetchall()
    for name,source,candidate,raw,status in rows:
        item=json.loads(raw)
        if only_bound and not item.get('separate_local_review_report'):
            continue
        if item.get('description_md5') not in index.get(name,set()):
            continue
        original=item.get('original_short','')+' '+item.get('original_long','')
        if (source_held(item) or revision_blocked(item,blocked)
            or requires_scope_review(item.get('original_short'),item.get('original_long'))
            or RISK.search(original) or structure_issues(item['original_long'],item['candidate_long'])
            or triage(item)['issues']):
            continue
        try:
            validate(dict(item,language_checked=True))
        except ValueError:
            continue
        evidence=local_evidence(item,source,candidate)
        if not evidence:
            continue
        if item.get('separate_local_review_report'):
            from ddtp_import_agent_reviews import bound_separate_review
            separate=bound_separate_review(item,source,candidate)
            if not separate:
                # A stale or incomplete bound review must never become a pass.
                continue
            evidence['separate_local_comparison']=separate
        with db:
            # The exact hash-bound report already contains all five current
            # checks. Avoid repeating that QA behind unrelated queued work.
            changed=db.execute("UPDATE jobs SET status='assistant_compared',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status=?",
                               (json.dumps(evidence,ensure_ascii=False),name,source,candidate,status)).rowcount
        count+=changed
        if count>=limit:
            break
    return count
