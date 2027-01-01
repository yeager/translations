"""Select explicitly reviewed replacements without replaying prior writes."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
ROOT=Path(__file__).resolve().parent

def replacements():
    p=ROOT/'DDTP-archive-replacements.json'
    return json.loads(p.read_text()) if p.exists() else {}

def obsolete(row,batch,manifest):
    entry=manifest.get(row['package'],{})
    return (entry.get('old_batch')==batch and entry.get('old_source_sha256',entry.get('source_sha256'))==row['source_sha256']
            and entry.get('old_candidate_sha256')==candidate_sha(row)
            and bool(entry.get('note')))

def already_done(row,latest,manifest):
    previous=latest.get(row['package'])
    if previous is None:return False
    # A lexical false positive rejected before preflight can be rechecked
    # after triage recognizes the exact translated expansion.
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and previous.get('reason')=='Review gate: '+row['package']
        and previous.get('source_sha256')==row['source_sha256']
        and previous.get('candidate_sha256')==candidate_sha(row)):
        from ddtp_advisory_triage import triage
        if not triage(row)['issues']:
            return False
    # FetchPending is emitted before any translation POST. Recheck the same
    # revision after an hour; submit_new observes an existing fetch first.
    if (previous.get('status')=='package_needs_check'
        and previous.get('reason')=='Translation form still fetching; defer this package'
        and previous.get('description_id')==row.get('description_id')
        and previous.get('description_id') is not None
        and previous.get('source_sha256')==row['source_sha256']
        and previous.get('candidate_sha256')==candidate_sha(row)
        and isinstance(previous.get('timestamp'),(int,float))
        and time.time()-previous['timestamp']>=3600):
        return False
    # A review-gate refusal happened before write_started. A corrected,
    # hash-bound exception can unblock the same text without replaying a POST.
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and previous.get('reason')=='Review gate: '+row['package']
        and previous.get('source_sha256')==row['source_sha256']
        and previous.get('candidate_sha256')==candidate_sha(row)):
        from ddtp_advisory_triage import valid_review_exception
        if valid_review_exception(row,row.get('triage_exception')):
            return False
    # This status is written only before write_started becomes true.
    # A DNS resolution failure cannot have reached the submission endpoint.
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and 'Temporary failure in name resolution' in previous.get('reason','')
        and previous.get('source_sha256')==row['source_sha256']
        and previous.get('candidate_sha256')==candidate_sha(row)
        and time.time()-previous.get('timestamp',time.time())>=1800):
        return False
    # Transport failed before write_started. Retry the identical revision only
    # after cooldown; uncertain writes retain attempt_started and are reconciled.
    from ddtp_network_backoff import transport_error
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and previous.get('source_sha256')==row['source_sha256']
        and previous.get('candidate_sha256')==candidate_sha(row)
        and transport_error(previous.get('reason',''))
        and isinstance(previous.get('timestamp'), (int,float))
        and time.time()-previous['timestamp']>=1800):
        return False
    entry=manifest.get(row['package'],{})
    # A review-gate refusal happened before any network write. A separately
    # checked replacement may retain the source while correcting the draft.
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and previous.get('reason')=='Review gate: '+row['package']
        and previous.get('source_sha256')==entry.get('old_source_sha256')
        and previous.get('candidate_sha256')==entry.get('old_candidate_sha256')
        and row['source_sha256']==entry.get('source_sha256')
        and candidate_sha(row)==entry.get('new_candidate_sha256')
        and entry.get('note')):
        return False
    # A new active description can supersede an older saved description.
    # Require explicit source and ID binding. The submitter rechecks the
    # active source, publication and pending queue before any write.
    if (entry.get('kind')=='changed_source_new_description'
        and previous.get('status')=='saved_verified'
        and previous.get('source_sha256')==entry.get('old_source_sha256')
        and previous.get('candidate_sha256')==entry.get('old_candidate_sha256')
        and previous.get('description_id')==entry.get('old_description_id')
        and row.get('description_id')==entry.get('new_description_id')
        and entry.get('new_description_id')!=entry.get('old_description_id')
        and row['source_sha256']==entry.get('source_sha256')
        and row['source_sha256']!=previous.get('source_sha256')
        and candidate_sha(row)==entry.get('new_candidate_sha256')
        and entry.get('note')):
        return False
    # A transport failure before any write may be superseded by a documented
    # replacement. An attempted POST must still be reconciled first.
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and (entry.get('kind')!='review_gate_refusal'
             or previous.get('reason')=='Review gate: '+row['package'])
        and previous.get('source_sha256')==entry.get('old_source_sha256',entry.get('source_sha256'))
        and previous.get('candidate_sha256')==entry.get('old_candidate_sha256')
        and row['source_sha256']==entry.get('source_sha256')
        and candidate_sha(row)==entry.get('new_candidate_sha256') and entry.get('note')):
        return False
    # The recorded pre-write failure may belong to an older batch for the
    # same source. Only network failures without a description ID qualify.
    from ddtp_network_backoff import transport_error
    if (previous.get('status')=='package_needs_check'
        and previous.get('description_id') is None
        and transport_error(previous.get('reason',''))
        and previous.get('source_sha256')==entry.get('source_sha256')==row['source_sha256']
        and candidate_sha(row)==entry.get('new_candidate_sha256') and entry.get('note')):
        return False
    # Only a locally rejected, explicitly superseded revision may be replaced
    # automatically. A successful or uncertain POST always needs reconciliation.
    if (previous.get('status')=='structure_needs_check'
        and previous.get('candidate_sha256')==entry.get('old_candidate_sha256')
        and row['source_sha256']==entry.get('source_sha256')
        and candidate_sha(row)==entry.get('new_candidate_sha256')
        and entry.get('note')):
        return False
    # A superseded English source may have been rejected before any POST.
    # Only an explicitly documented replacement can proceed in that case.
    if (previous.get('status')=='source_needs_check'
        and entry.get('old_source_sha256')
        and previous.get('source_sha256')==entry['old_source_sha256']
        and previous.get('candidate_sha256')==entry.get('old_candidate_sha256')
        and row['source_sha256']==entry.get('source_sha256')
        and candidate_sha(row)==entry.get('new_candidate_sha256')
        and entry.get('note')):
        return False
    return True
