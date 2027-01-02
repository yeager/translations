"""Read exact revision holds immediately before a DDTSS write."""
from ddtp_package_flags import blocked_revisions
from ddtp_queue_correct_worker import candidate_sha
from ddtp_semantic_hold import semantic_hold
from ddtp_workbench_semantic_stage import source_held


def held_reason(row):
    """Return the active hold for this source/candidate revision, if any."""
    if source_held(row):
        return 'source hold'
    reason = semantic_hold(row)
    if reason:
        return 'semantic hold: ' + reason
    key = row['package'], row['source_sha256'], candidate_sha(row)
    if key in blocked_revisions():
        return 'manual source-comparison hold'
    return None


def require_unheld(row):
    reason = held_reason(row)
    if reason:
        raise ValueError(f"{row['package']}: {reason}")
