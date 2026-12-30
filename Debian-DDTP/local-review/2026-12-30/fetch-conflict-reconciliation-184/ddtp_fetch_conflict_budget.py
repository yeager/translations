"""Limit repeated pre-submit refusals for an unchanged revision."""
from ddtp_queue_correct_worker import candidate_sha

MAX_REFUSALS = 3

def refusal_count(history, package, source_sha, candidate_sha):
    # Recovered timestamp entries can repeat an original refusal.
    events=set()
    for row in history:
        if (row.get('package') != package or row.get('status') != 'needs_check_existing'
            or row.get('reason') != 'fetch_conflict'
            or row.get('source_sha256') != source_sha
            or row.get('candidate_sha256') != candidate_sha):
            continue
        stamp=row.get('timestamp')
        if isinstance(stamp,(int,float)):
            events.add(stamp)
    return len(events)

def retry_budget_available(history, row):
    return refusal_count(history,row['package'],row['source_sha256'],
                         candidate_sha(row)) < MAX_REFUSALS
