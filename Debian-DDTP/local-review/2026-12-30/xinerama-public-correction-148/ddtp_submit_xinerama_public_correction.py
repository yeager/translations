#!/usr/bin/env python3
"""Guarded owner corrections for the source-compared public Xinerama draft."""
import argparse
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_send_parallel import verify_description, submit_new, source_form_matches
from ddtp_server_format import format_equivalent
from ddtp_verify_public import public_description, difference_kind
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_write_gate import paced_write
from ddtp_prepare_xinerama_public_correction import NOTES

ROOT = Path(__file__).resolve().parent
BATCH = ROOT/'DDTP-xinerama-public-corrections.json'
LOG = ROOT/'DDTP-xinerama-public-submissions.jsonl'
BASE = 'https://ddtp.debian.org/ddtss/index.cgi/sv'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', required=True, choices=sorted(NOTES))
    parser.add_argument('--submit', action='store_true')
    args = parser.parse_args()
    name = args.package
    raw = BATCH.read_bytes()
    qa = json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    evidence = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-xinerama-public-correction-evidence.json').read_text())}
    row = next(r for r in json.loads(raw) if r['package'] == name)
    check = next(r for r in qa['rows'] if r['package'] == name)
    proof = evidence[name]
    if (qa['batch_sha256'] != hashlib.sha256(raw).hexdigest()
        or not check['all_five_reports_current'] or check['lint_errors']
        or check['candidate_sha256'] != candidate_sha(row)
        or proof['candidate_sha256'] != candidate_sha(row)
        or proof['source_sha256'] != sha(row['original_short'],row['original_long'])
        or proof['method'] != 'local_assistant_source_comparison'
        or not proof.get('note') or issues(row)
        or structure_issues(row['original_long'],row['candidate_long'])
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(row['original_short']+' '+row['original_long'])):
        raise ValueError('Local correction evidence is invalid')
    with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        records, previous = current_submitted_index(ROOT)
        old = previous.get(name)
        if (not old or old['source_sha256'] != proof['source_sha256']
            or candidate_sha(old) != proof['previous_candidate_sha256']):
            raise ValueError('Previous saved revision changed')
        history = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
        if any(r['package'] == name for r in history):
            raise ValueError('Previous attempt requires reconciliation')
        desc, published = verify_description(dict(row,description_id=None), delay=10,
                                             with_publication=True)
        if not published or desc != records[name]['description_id']:
            raise ValueError('Current published source differs')
        time.sleep(10)
        _, short, long = public_description(name,desc)
        if short is not None and difference_kind(short,long,row['candidate_short'],row['candidate_long']) == 'match':
            print('Already public',name)
            return
        if short is None or difference_kind(short,long,old['candidate_short'],old['candidate_long']) != 'match':
            raise ValueError('Public previous text differs')
        dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise RuntimeError('Verified Yeager session unavailable')
        time.sleep(10)
        statuses = client.get_package_statuses()
        if name in statuses['pending_translation'] or any(r['package']==name for r in statuses['pending_review']):
            raise ValueError('Work already pending')
        if BATCH.read_bytes() != raw:
            raise ValueError('Batch changed')
        if not args.submit:
            print('Preflight verified',name,desc)
            return
        base = dict(package=name,description_id=desc,source_sha256=proof['source_sha256'],
                    candidate_sha256=candidate_sha(row),account='yeager')
        append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
        try:
            status, body = paced_write(client._request,BASE+'/fetch',
                                      data={'package':str(desc),'force':'yes'})
            client._check_error(body)
            if status != 200 or 'Fetched' not in body or 'forreview/'+name in body:
                raise ValueError('Force fetch unavailable')
            submit_new(client,row,desc)
            time.sleep(2)
            page = client.get_review_page(name)
            if (page['owner'] != 'yeager'
                or not source_form_matches(page['short_orig'],row['original_short'])
                or not source_form_matches(page['long_orig'],row['original_long'])
                or not format_equivalent(page['short_trans'],page['long_trans'],
                                         row['candidate_short'],row['candidate_long'])):
                raise ValueError('Read-back differs')
        except Exception as exc:
            append(LOG,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
            raise
        append(LOG,dict(base,status='saved_verified',timestamp=time.time()))
        print('Saved and read back',name)

if __name__ == '__main__':
    main()
