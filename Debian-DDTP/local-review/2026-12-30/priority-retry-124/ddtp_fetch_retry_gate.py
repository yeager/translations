"""Shared validation for explicitly deferred fetch conflicts."""
from ddtp_queue_correct_worker import candidate_sha
COOLDOWN=6*60*60
def retry_allowed(row,previous,now):
 return bool(row and previous.get('status')=='needs_check_existing'
    and previous.get('reason')=='fetch_conflict' and previous.get('timestamp')
    and now-previous['timestamp']>=COOLDOWN
    and previous.get('source_sha256')==row['source_sha256']
    and previous.get('candidate_sha256')==candidate_sha(row))


def revised_retry_allowed(row, previous, now, replacement):
 """Allow one explicitly documented revision after a pre-submit fetch refusal."""
 return bool(row and replacement.get('kind')=='fetch_conflict_revised_candidate'
    and previous.get('status')=='needs_check_existing'
    and previous.get('reason')=='fetch_conflict'
    and isinstance(previous.get('timestamp'), (int, float))
    and now-previous['timestamp']>=COOLDOWN
    and previous.get('description_id')==row.get('description_id')
    and replacement.get('description_id')==row.get('description_id')
    and previous.get('source_sha256')==row.get('source_sha256')==replacement.get('source_sha256')
    and previous.get('candidate_sha256')==replacement.get('old_candidate_sha256')
    and candidate_sha(row)==replacement.get('new_candidate_sha256')
    and previous.get('candidate_sha256')!=candidate_sha(row)
    and replacement.get('note'))
