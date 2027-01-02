#!/usr/bin/env python3
"""Guarded owner-edit recovery for the exact pending python3-websockets revision.

Read-only by default. Never fetches, forces, or approves a translation.
"""
import argparse
import fcntl
import hashlib
import inspect
import json
import re
import time
from pathlib import Path

from ddtp_queue_correct_worker import dc, correct_one, sha, candidate_sha, append, review_count
from ddtp_submit_signed_corrections import signed_previous
from ddtp_signed_published_sources import signed_pairs

ROOT = Path(__file__).resolve().parent
BATCH = ROOT / '.ddtp-signed-qa/staged-602/DDTP-signed-qa-fixes-602.json'
QA = BATCH.with_name(BATCH.stem + '-alla-granskningar.json')
JOURNAL = ROOT / 'DDTP-websockets-602-owner-recovery.jsonl'
SOURCE_JOURNAL = ROOT / 'DDTP-signed-force-submissions.jsonl'
PACKAGE = 'python3-websockets'
DESC_ID = 330041
BASE = 'https://ddtp.debian.org/ddtss/index.cgi/sv/'


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def load_evidence(batch=BATCH, qa_path=QA, source_journal=SOURCE_JOURNAL):
    row, = json.loads(batch.read_text())
    report = json.loads(qa_path.read_text())
    check, = report['rows']
    candidate = candidate_sha(row)
    if (row['package'] != PACKAGE or row['description_md5'] != '03d4167229868aa289f6f4f6aabf74fb'
        or report['batch_sha256'] != hashlib.sha256(batch.read_bytes()).hexdigest()
        or report['all_five_reports_current'] != 1 or report['surface_validation_errors']
        or report['lint_errors'] or report['lint_warnings']
        or report['tools'] != ['svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology']
        or (check['package'],check['source_sha256'],check['candidate_sha256'])
           != (PACKAGE,row['source_sha256'],candidate)
        or not check['all_five_reports_current'] or check['lint_errors'] or check['lint_warnings']
        or not all(check['tools_current'].get(tool) is True for tool in report['tools'])):
        raise ValueError('Staged correction or five-tool QA changed')
    signed_previous(row, batch)  # Requires current signed source, separate Malin proof, exact predecessor.
    if sha(row['original_short'],row['original_long']) != row['source_sha256']:
        raise ValueError('English source hash differs')
    history = [r for r in records(source_journal) if r.get('package') == PACKAGE
               and r.get('description_id') == DESC_ID]
    saved = [r for r in history if r.get('status') == 'saved_verified'
             and r.get('source_sha256') == row['source_sha256']]
    if not saved:
        raise ValueError('No verified earlier owner save')
    # An unresolved newer attempt cannot be inferred away from the review form.
    latest = max(saved, key=lambda r:r['timestamp'])
    if any(r.get('timestamp',0) > latest['timestamp'] for r in history):
        raise ValueError('Newer owner attempt requires reconciliation')
    old_hash = latest['candidate_sha256']
    if old_hash in (candidate, row['signed_previous_sha256']):
        raise ValueError('Expected distinct pending predecessor')
    return row, old_hash


class ExactSourceDisplayClient:
    """Restore the one source leading space removed by DDTSSClient's .strip().

    This wrapper is private to the exact 602 owner-edit. It rejects every
    other source difference and does not alter Swedish text or account state.
    """
    def __init__(self, client, row):
        self.client = client
        self.row = row

    def __getattr__(self, name):
        return getattr(self.client, name)

    def get_review_page(self, package):
        page = self.client.get_review_page(package)
        expected = self.row['original_long']
        if (package != PACKAGE or page.get('short_orig') != self.row['original_short']
            or not expected.startswith(' ') or expected.startswith('  ')
            or page.get('long_orig') != expected[1:]):
            raise ValueError('Live source differs beyond documented leading-space display trim')
        return dict(page, long_orig=expected)


def exact_pending(client, row, old_hash, delay=time.sleep):
    statuses = client.get_package_statuses()
    matches = [r for r in statuses['pending_review'] if r['package'] == PACKAGE]
    if not matches or len(matches) > 2 or any(review_count(r.get('note')) != 0 for r in matches):
        raise ValueError('Pending entry missing, ambiguous, or already reviewed')
    if len(matches) == 2:
        if matches[0].get('note') != matches[1].get('note'):
            raise ValueError('Duplicate pending entries have different notes')
        delay(10)
        status, body = client._request(BASE)
        ids = set(re.findall(r'forreview/' + PACKAGE + r'\?(\d+)', body))
        if status != 200 or len(ids) != 1:
            raise ValueError('Duplicate pending entries do not identify one revision')
    page = client.get_review_page(PACKAGE)
    if (page['owner'] != 'yeager'
        or sha(page['short_orig'],page['long_orig']) != row['source_sha256']
        or sha(page['short_trans'],page['long_trans']) != old_hash):
        raise ValueError('Live owner, source, or Swedish predecessor differs')
    return page


def reconciled_prewrite_journal(journal, row, old_hash):
    history = records(journal)
    if not history:
        return False
    candidate = candidate_sha(row)
    identity = (PACKAGE,row['source_sha256'],old_hash,candidate,DESC_ID)
    if (len(history) != 3 or [r.get('status') for r in history]
        != ['attempt_started','needs_check','prewrite_refused']
        or any(tuple(r.get(k) for k in ('package','source_sha256','old_candidate_sha256',
                                         'candidate_sha256','description_id')) != identity
               for r in history)
        or history[1].get('error') != PACKAGE + ': candidate paragraph structure differs from source'
        or history[2].get('reason') != 'verified_prewrite_paragraph_check'):
        raise ValueError('Prior recovery attempt requires reconciliation')
    return True


def reconcile_prewrite_refusal(journal=JOURNAL):
    history = records(journal)
    if (len(history) != 2 or [r.get('status') for r in history]
        != ['attempt_started','needs_check']
        or history[1].get('error') != PACKAGE + ': candidate paragraph structure differs from source'
        or any(history[0].get(k) != history[1].get(k) for k in
               ('package','source_sha256','old_candidate_sha256','candidate_sha256','description_id'))):
        raise ValueError('No exact prewrite paragraph refusal to reconcile')
    source = inspect.getsource(correct_one)
    if source.index("candidate paragraph structure differs from source") > source.index('paced_submit_review('):
        raise ValueError('Paragraph check is not proven prewrite')
    row, old_hash = load_evidence()
    if tuple(history[0].get(k) for k in ('package','source_sha256','old_candidate_sha256',
                                         'candidate_sha256','description_id')) != (
            PACKAGE,row['source_sha256'],old_hash,candidate_sha(row),DESC_ID):
        raise ValueError('Refusal does not bind current candidate and predecessor')
    append(journal,dict({k:history[0][k] for k in
                         ('package','source_sha256','old_candidate_sha256','candidate_sha256','description_id')},
                        status='prewrite_refused',reason='verified_prewrite_paragraph_check',
                        account_action=False,timestamp=time.time()))


def run(client, apply=False, batch=BATCH, qa_path=QA, source_journal=SOURCE_JOURNAL,
        journal=JOURNAL, delay=time.sleep):
    row, old_hash = load_evidence(batch, qa_path, source_journal)
    reconciled_prewrite_journal(journal, row, old_hash)
    client = ExactSourceDisplayClient(client, row)
    exact_pending(client, row, old_hash, delay=delay)
    if not apply:
        return {'status':'ready_owner_edit','package':PACKAGE,'source_sha256':row['source_sha256'],
                'old_candidate_sha256':old_hash,'candidate_sha256':candidate_sha(row),
                'account_action':False}
    base = {'package':PACKAGE,'source_sha256':row['source_sha256'],
            'old_candidate_sha256':old_hash,'candidate_sha256':candidate_sha(row),
            'description_id':DESC_ID}
    append(journal,dict(base,status='attempt_started',timestamp=time.time()))
    try:
        result = correct_one(client,'yeager',dict(row,translation_sha256=old_hash),
                             owner_edit=True,initial_only=True,expected_owner='yeager',
                             expected_review_count=0)
        append(journal,dict(base,status='saved_verified',owner_after=result['owner_after'],
                            review_count_before=result.get('review_count_before'),timestamp=time.time()))
        return result
    except Exception as exc:
        append(journal,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
        raise


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true',help='Perform one globally paced owner edit after exact live recheck')
    args=parser.parse_args()
    with (ROOT / '.ddtp-websockets-602-owner-recovery.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
        dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
        client=dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise ValueError('Yeager session unavailable')
        print(json.dumps(run(client,apply=args.apply),ensure_ascii=False))


if __name__ == '__main__':
    main()
