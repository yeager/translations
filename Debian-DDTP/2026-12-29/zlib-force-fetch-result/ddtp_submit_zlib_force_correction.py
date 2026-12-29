#!/usr/bin/env python3
"""Submit the verified zlib correction as a new Yeager translation."""
import fcntl
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import public_exact
from ddtp_send_parallel import verify_description, submit_new, source_form_matches
from ddtp_server_format import format_equivalent
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_write_gate import paced_write

ROOT = Path(__file__).resolve().parent
BATCH = ROOT / 'DDTP-signed-qa-fixes-009.json'
LOG = ROOT / 'DDTP-zlib-force-submission.jsonl'


def main():
    with (ROOT / '.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if LOG.exists() and LOG.stat().st_size:
            raise ValueError('Previous attempt requires reconciliation')
        raw = BATCH.read_bytes()
        rows = json.loads(raw)
        qa = json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
        if len(rows) != 1 or qa['batch_sha256'] != hashlib.sha256(raw).hexdigest():
            raise ValueError('Invalid batch')
        row, check = rows[0], qa['rows'][0]
        inv = ROOT / '.ddtp-signed-qa' / row['release_sha256'] / row['signed_inventory']
        data = inv.read_bytes()
        if hashlib.sha256(data).hexdigest() != row['signed_inventory_sha256']:
            raise ValueError('Signed inventory changed')
        old = next(r for r in json.loads(data) if r['package'] == row['package'])
        if (row['package'] != 'zlib1g' or sha(row['original_short'],row['original_long']) != row['source_sha256']
            or candidate_sha(old) != row['signed_previous_sha256']
            or check['candidate_sha256'] != candidate_sha(row)
            or check['source_sha256'] != row['source_sha256']
            or not check['all_five_reports_current'] or check['lint_errors']
            or structure_issues(row['original_long'],row['candidate_long']) or issues(row)):
            raise ValueError('Correction evidence differs')
        desc, published = verify_description(dict(row, description_id=15264),delay=10,with_publication=True)
        if not published or public_exact(row['package'], row['original_short'],row['original_long'],
                old['candidate_short'],old['candidate_long'],description_ids=[desc]) != desc:
            raise ValueError('Published previous revision differs')
        dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise ValueError('Yeager session unavailable')
        time.sleep(10)
        statuses = client.get_package_statuses()
        if (row['package'] in statuses['pending_translation']
            or any(r['package']==row['package'] for r in statuses['pending_review'])):
            raise ValueError('Translation or review already pending')
        previous = ROOT / 'DDTP-zlib-submission.jsonl'
        prior = [json.loads(line) for line in previous.read_text().splitlines()]
        if not prior or prior[-1].get('status') != 'fetch_rejected_before_translation_post':
            raise ValueError('Previous attempt not reconciled')
        base = dict(package=row['package'], description_id=desc, source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row), account='yeager')
        append(LOG, dict(base,status='attempt_started',timestamp=time.time()))
        try:
            # The official Fetch specific description form exposes force=yes.
            # Use it only after confirming no live pending work.
            from ddtp_queue_review_corrected import canon
            base_url = 'https://ddtp.debian.org/ddtss/index.cgi/sv'
            status, body = paced_write(client._request, base_url+'/fetch',
                                       data={'package':str(desc), 'force':'yes'})
            client._check_error(body)
            if status != 200 or 'Fetched' not in body or 'forreview/zlib1g' in body:
                raise ValueError('Force fetch did not yield an available translation')
            append(LOG,dict(base,status='fetched',timestamp=time.time()))
            submit_new(client,row,desc)
            time.sleep(2)
            page = client.get_review_page(row['package'])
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
        print('zlib1g saved and read back')


if __name__ == '__main__':
    main()
