#!/usr/bin/env python3
"""Submit a single verified signed-release correction via DDTSS's documented form.

Dry-run by default. Never retry a recorded attempt or replace pending work.
"""
import argparse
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
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_write_gate import paced_write
from ddtp_signed_write_history import blocks_write

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'DDTP-signed-force-submissions.jsonl'
BASE = 'https://ddtp.debian.org/ddtss/index.cgi/sv'


def pending_matches(page, row):
    """Compare the complete pending source and Swedish text to this revision."""
    from ddtp_queue_review_corrected import canon
    return (page.get('package') == row['package']
            and all(canon(page.get(field, '')) == canon(row[key])
                    for field, key in (('short_orig', 'original_short'),
                                       ('long_orig', 'original_long'),
                                       ('short_trans', 'candidate_short'),
                                       ('long_trans', 'candidate_long'))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', required=True)
    parser.add_argument('--package', required=True)
    parser.add_argument('--submit', action='store_true')
    args = parser.parse_args()
    if not __import__('re').fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', args.batch):
        raise ValueError('Invalid batch')
    batch = ROOT / args.batch
    raw = batch.read_bytes()
    qa = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    if qa['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise ValueError('Stale QA')
    row = next(r for r in json.loads(raw) if r['package'] == args.package)
    check = next(r for r in qa['rows'] if r['package'] == args.package)
    inv = ROOT/'.ddtp-signed-qa'/row['release_sha256']/row['signed_inventory']
    data = inv.read_bytes()
    if hashlib.sha256(data).hexdigest() != row['signed_inventory_sha256']:
        raise ValueError('Signed inventory changed')
    old = next(r for r in json.loads(data) if r['package'] == args.package)
    source = row['original_short']+' '+row['original_long']
    if (sha(row['original_short'],row['original_long']) != row['source_sha256']
        or old['source_sha256'] != row['source_sha256']
        or candidate_sha(old) != row['signed_previous_sha256']
        or candidate_sha(old) == candidate_sha(row)
        or check['candidate_sha256'] != candidate_sha(row)
        or check['source_sha256'] != row['source_sha256']
        or not check['all_five_reports_current'] or check['lint_errors']
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(source) or structure_issues(row['original_long'],row['candidate_long'])
        or issues(row)):
        raise ValueError('Correction evidence differs')
    desc, published = verify_description(dict(row, description_id=None), delay=10,
                                         with_publication=True)
    if not published:
        raise ValueError('Previous revision is not published')
    if public_exact(args.package,row['original_short'],row['original_long'],
                    row['candidate_short'],row['candidate_long'],description_ids=[desc]):
        print('Already public', args.package)
        return
    if public_exact(args.package,row['original_short'],row['original_long'],
                    old['candidate_short'],old['candidate_long'],description_ids=[desc]) != desc:
        raise ValueError('Published previous revision differs')
    if not args.submit:
        print('Verified proposal', args.package, desc)
        return
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise ValueError('Yeager session unavailable')
    with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        history = [json.loads(l) for l in LOG.read_text().splitlines()] if LOG.exists() else []
        if blocks_write(args.package, candidate_sha(row), history):
            raise ValueError('Previous attempt requires reconciliation')
        time.sleep(10)
        statuses = client.get_package_statuses()
        if any(r['package'] == args.package for r in statuses['pending_review']):
            page = client.get_review_page(args.package)
            if pending_matches(page, row):
                print('Exact correction already pending', args.package)
                return
            raise ValueError('Work already pending')
        if args.package in statuses['pending_translation']:
            raise ValueError('Work already pending')
        if batch.read_bytes() != raw:
            raise ValueError('Batch changed')
        base = dict(package=args.package,description_id=desc,source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),account='yeager')
        append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
        try:
            status, body = paced_write(client._request,BASE+'/fetch',
                                       data={'package':str(desc),'force':'yes'})
            client._check_error(body)
            if status != 200 or 'Fetched' not in body or 'forreview/'+args.package in body:
                raise ValueError('Force fetch did not yield available translation')
            append(LOG,dict(base,status='fetched',timestamp=time.time()))
            submit_new(client,row,desc)
            time.sleep(2)
            page = client.get_review_page(args.package)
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
        print('Saved and read back', args.package)


if __name__ == '__main__':
    main()
