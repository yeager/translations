"""Read exact, current batch QA without selecting incomplete revisions."""
import hashlib
import json
from functools import lru_cache

from ddtp_queue_correct_worker import candidate_sha


def qa_row_ready(row, check):
    return bool(check and check.get('all_five_reports_current')
                and not check.get('lint_errors')
                and check.get('source_sha256') == row.get('source_sha256')
                and check.get('candidate_sha256') == candidate_sha(row))


@lru_cache(maxsize=256)
def _read_checks(batch, batch_stamp, report_stamp):
    report = batch.with_name(batch.stem + '-alla-granskningar.json')
    try:
        data = json.loads(report.read_text())
        if data.get('batch_sha256') != hashlib.sha256(batch.read_bytes()).hexdigest():
            return {}
        return {r['package']: r for r in data['rows']}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def batch_checks(batch):
    try:
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        a, b = batch.stat(), report.stat()
        return _read_checks(batch, (a.st_mtime_ns, a.st_size),
                            (b.st_mtime_ns, b.st_size))
    except OSError:
        return {}
