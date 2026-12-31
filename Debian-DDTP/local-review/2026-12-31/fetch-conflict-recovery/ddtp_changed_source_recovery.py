"""Authorize a changed source only after an exact prior verified save."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_revision_selection import already_done

ROOT = Path(__file__).resolve().parent
JOURNAL = ROOT / 'DDTP-archive-yeager-submissions.jsonl'
MANIFEST = ROOT / 'DDTP-archive-replacements.json'


def latest_receipt(package):
    latest = None
    if JOURNAL.exists():
        with JOURNAL.open() as stream:
            for line in stream:
                if not line.endswith('\n'):
                    break
                row = json.loads(line)
                if row.get('package') == package:
                    latest = row
    return latest



def conflicting_receipt(package, description_id):
    """Recognize a prior fetch refusal for this exact live description."""
    prior = latest_receipt(package)
    if (prior and prior.get('status') == 'needs_check_existing'
        and prior.get('reason') == 'fetch_conflict'
        and prior.get('description_id') == description_id):
        return prior
    return None


def replacement_for(row, manifest=None):
    """Call only after an exact, unpublished live source lookup."""
    if (not row.get('live_source_checked') or not isinstance(row.get('description_id'), int)
        or sha(row['original_short'], row['original_long']) != row['source_sha256']):
        return None
    prior = latest_receipt(row['package'])
    if (not prior or prior.get('status') != 'saved_verified'
        or not prior.get('source_sha256') or not prior.get('candidate_sha256')
        or not prior.get('description_id') or prior['description_id'] == row['description_id']
        or prior['source_sha256'] == row['source_sha256']):
        return None
    if manifest is None:
        manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    previous = manifest.get(row['package'])
    if previous and (previous.get('source_sha256') != prior['source_sha256']
                     or previous.get('new_candidate_sha256') != prior['candidate_sha256']):
        return None
    replacement = dict(kind='changed_source_new_description',
        old_source_sha256=prior['source_sha256'], old_candidate_sha256=prior['candidate_sha256'],
        old_description_id=prior['description_id'], new_description_id=row['description_id'],
        source_sha256=row['source_sha256'], new_candidate_sha256=candidate_sha(row),
        note='Different active source verified live after an exact prior saved receipt. '
             'The new description was unpublished at lookup; submission rechecks the live queue.')
    if already_done(row, {row['package']: prior}, {row['package']: replacement}):
        return None
    return replacement
