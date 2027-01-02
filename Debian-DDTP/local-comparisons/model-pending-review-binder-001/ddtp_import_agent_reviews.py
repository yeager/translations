#!/usr/bin/env python3
"""Attach separately recorded local agent findings to exact queued drafts."""
import json
import time
from pathlib import Path
from ddtp_agent_review_evidence import ROOT, digest, verified_finding
from ddtp_import_compared_drafts import local_evidence


def bound_separate_review(item, source, candidate, root=ROOT):
    """Return only a review bound to this exact local comparison and QA."""
    filename = item.get('separate_local_review_report')
    if not filename or Path(filename).name != filename:
        return None
    try:
        path = root / filename
        report_hash = digest(path)
        if report_hash != item.get('separate_local_review_sha256'):
            return None
        report = json.loads(path.read_text())
        comparison_name = item.get('local_comparison_report')
        if not comparison_name or Path(comparison_name).name != comparison_name:
            return None
        comparison = json.loads((root / comparison_name).read_text())
        if (report.get('signed_source_verified') is not True
                or report.get('batch') != comparison.get('batch')
                or report.get('batch_sha256') != comparison.get('batch_sha256')
                or report.get('qa_sha256') != comparison.get('qa_sha256')
                or report.get('qa_report') != Path(comparison['batch']).stem + '-alla-granskningar.json'
                or not local_evidence(item, source, candidate, root)):
            return None
        finding = verified_finding(filename, report_hash, item, source, candidate, root)
        if (not finding or finding['verdict'] != 'equivalent'
                or finding['note'] != item.get('separate_local_review_note')):
            return None
        comparison_finding = next(r for r in comparison['rows'] if r['package'] == item['package'])
        # The author and independent reviewer write their own observations.
        # Exact source, candidate, batch, QA and report hashes already bind
        # both findings; their prose need not be identical.
        if (comparison_finding.get('finding') != 'semantically_equivalent'
                or not isinstance(comparison_finding.get('note'), str)
                or not comparison_finding['note'].strip()):
            return None
        return dict(method='separate_local_agent', report=filename,
                    report_sha256=report_hash, timestamp=time.time(), passed=True,
                    independent_account_review=False)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return None


def import_agent_reviews(db, root=ROOT):
    count = 0
    for path in sorted(root.glob('malin-independent-*.json')):
        try:
            report = json.loads(path.read_text())
            report_hash = digest(path)
            names = {r['package'] for r in report['rows']}
        except (OSError, ValueError, KeyError, TypeError):
            continue
        for name in sorted(names):
            rows = db.execute("""SELECT source,candidate,item,evidence FROM jobs
                WHERE package=? AND status='assistant_compared'""", (name,)).fetchall()
            for source, candidate, raw, evidence in rows:
                item, entry = json.loads(raw), json.loads(evidence or '{}')
                if not entry.get('local_comparison_report_sha256'):
                    continue
                finding = verified_finding(path.name, report_hash, item, source, candidate, root)
                if not finding or not local_evidence(item, source, candidate, root):
                    continue
                separate = entry.get('separate_local_comparison') or {}
                if separate.get('method') == 'separate_local_agent':
                    continue
                entry['separate_local_comparison'] = dict(
                    method='separate_local_agent', report=path.name, report_sha256=report_hash,
                    timestamp=time.time(), passed=finding['verdict'] == 'equivalent',
                    independent_account_review=False)
                status = 'assistant_compared' if finding['verdict'] == 'equivalent' else 'needs_check'
                with db:
                    count += db.execute("""UPDATE jobs SET evidence=?,status=?,retry=0
                        WHERE package=? AND source=? AND candidate=?
                        AND status='assistant_compared' AND evidence IS ?""",
                        (json.dumps(entry, ensure_ascii=False), status, name, source, candidate,
                         evidence)).rowcount
    return count
