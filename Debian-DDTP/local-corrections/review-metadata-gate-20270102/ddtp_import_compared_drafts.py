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


def import_compared(db, index, limit=100):
    count=0
    rows=db.execute("SELECT package,source,candidate,item FROM jobs WHERE status='model_pending' ORDER BY rank,package").fetchall()
    for name,source,candidate,raw in rows:
        item=json.loads(raw)
        if item.get('description_md5') not in index.get(name,set()):
            continue
        evidence=local_evidence(item,source,candidate)
        if not evidence:
            continue
        with db:
            changed=db.execute("UPDATE jobs SET status='assistant_compared',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                               (json.dumps(evidence,ensure_ascii=False),name,source,candidate)).rowcount
        count+=changed
        if count>=limit:
            break
    return count
