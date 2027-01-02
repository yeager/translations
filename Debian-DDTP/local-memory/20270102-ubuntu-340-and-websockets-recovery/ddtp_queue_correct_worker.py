#!/usr/bin/env python3
"""Correct a reviewed Swedish DDTSS queue entry with live preconditions.

No approval is performed. Malin must review the new revision separately.
"""

import argparse
import fcntl
import getpass
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

from ddtp_language_pass import require_language_pass
from ddtp_write_gate import paced_write, paced_submit_review

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / 'ddtp-translate-kallkod' / 'src'))
import ddtp_translate.ddtss_client as dc


def sha(short, long):
    return hashlib.sha256((short + '\n' + long).encode()).hexdigest()


def candidate_sha(item):
    return sha(item['candidate_short'], item['candidate_long'])


def load_qa(path):
    source = path.read_bytes()
    rows = json.loads(source)
    report_path = path.with_name(path.stem + '-tool-input-alla-granskningar.json')
    tool_input = path.with_name(path.stem + '-tool-input.json')
    report = json.loads(report_path.read_text())
    tool_bytes = tool_input.read_bytes()
    if report['batch_sha256'] != hashlib.sha256(tool_bytes).hexdigest():
        raise ValueError('five-tool report does not match tool input')
    by_name = {row['package']:row for row in report['rows']}
    for item in rows:
        if item['action'] != 'changes' or not item.get('qa_note'):
            continue
        require_language_pass(path, item)
        row = by_name.get(item['package'])
        if (not row or row.get('source_sha256') != item['source_sha256']
                or row.get('candidate_sha256') != candidate_sha(item)
                or not row.get('all_five_reports_current') or row.get('lint_errors')):
            raise ValueError(f"{item['package']}: stale or failed five-tool report")
        if (not item['candidate_short'].strip() or not item['candidate_long'].strip()
                or len(item['candidate_short']) > 80
                or any(len(line)>80 for line in item['candidate_long'].splitlines())):
            raise ValueError(f"{item['package']}: invalid proposed text")
    return rows, hashlib.sha256(source).hexdigest()


def journal_path(path):
    return path.with_name(path.stem + '.corrections.jsonl')


def append(path, record):
    with path.open('a', encoding='utf-8') as output:
        output.write(json.dumps(record, ensure_ascii=False) + '\n')
        output.flush()
        os.fsync(output.fileno())


def existing(path):
    if not path.exists(): return set()
    latest = {}
    for line in path.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            latest[(row['package'], row['candidate_sha256'])] = row['status']
    return {key for key, status in latest.items() if status in ('saved','needs_check')}


def review_count(note):
    match = re.search(r'\bhad (\d+)\b', note or '')
    return int(match.group(1)) if match else 0


def awaiting_initial_review(row):
    note = row.get('note', '').lower()
    return ('needs initial review' in note
            or bool(re.search(r'\bowner,\s*had\s+0\b', note)))


def correct_one(client, alias, item, owner_edit=False, initial_only=False, expected_owner=None, expected_review_count=None):
    from ddtp_content_scope import requires_scope_review
    if requires_scope_review(item.get('original_short'),item.get('original_long')):
        raise ValueError('Description requires scope review')
    name = item['package']
    before_queue = next((row for row in client.get_package_statuses()['pending_review']
                         if row['package']==name), None)
    if before_queue is None:
        raise ValueError(f'{name}: no longer in review queue')
    if expected_review_count is not None and review_count(before_queue.get('note')) != expected_review_count:
        raise ValueError(f'{name}: review count changed')
    if initial_only and not awaiting_initial_review(before_queue):
        raise ValueError(f'{name}: revision has already entered review')
    before = client.get_review_page(name)
    if expected_owner is not None and before['owner'] != expected_owner:
        raise ValueError(f'{name}: revision owner changed')
    if (before['owner'] == alias
            and sha(before['short_orig'], before['long_orig']) == item['source_sha256']
            and sha(before['short_trans'], before['long_trans']) == candidate_sha(item)):
        return {'package': name, 'status': 'saved', 'account': alias,
                'source_sha256': item['source_sha256'],
                'candidate_sha256': candidate_sha(item), 'owner_after': alias,
                'reconciled_existing_revision': True}
    if owner_edit and (alias != 'yeager' or before['owner'] != alias):
        raise ValueError(f'{name}: owner edit requires the verified yeager revision')
    if not owner_edit and before['owner'] == alias:
        raise ValueError(f'{name}: {alias} owns current revision')
    if sha(before['short_orig'],before['long_orig']) != item['source_sha256']:
        raise ValueError(f'{name}: English source changed')
    if sha(before['short_trans'],before['long_trans']) != item['translation_sha256']:
        raise ValueError(f'{name}: current Swedish text changed')
    # A line-wrap-only change should never reset the remote review chain.
    from ddtp_queue_review_corrected import canon
    if (canon(before['short_trans']) == canon(item['candidate_short'])
            and canon(before['long_trans']) == canon(item['candidate_long'])):
        raise ValueError(f'{name}: correction changes only whitespace')
    # Existing queue text may have collapsed source paragraphs; that is one
    # reason to submit a correction. The candidate must restore source shape.
    # DDTSS accepts indentation on dot-only paragraph separators. Preserve
    # the exact number of source paragraphs without requiring equal spacing.
    dot_separator = r'\n[ \t]*\.[ \t]*\n'
    if len(re.split(dot_separator, before['long_orig'])) != len(re.split(dot_separator, item['candidate_long'])):
        raise ValueError(f'{name}: candidate paragraph structure differs from source')

    def recheck_revision():
        # Re-read while holding the global write lock, closing the race with
        # local review and submission workers.
        if initial_only or expected_review_count is not None:
            current = next((r for r in client.get_package_statuses()['pending_review']
                            if r['package']==name), None)
            if not current or (initial_only and not awaiting_initial_review(current)):
                raise ValueError(f'{name}: revision has already entered review')
            if expected_review_count is not None and review_count(current.get('note')) != expected_review_count:
                raise ValueError(f'{name}: review count changed')
        page = client.get_review_page(name)
        if (sha(page['short_orig'],page['long_orig']) != item['source_sha256']
                or sha(page['short_trans'],page['long_trans']) != item['translation_sha256']
                or page['owner'] != before['owner']):
            raise ValueError(f'{name}: revision changed immediately before write')
    # DDTSS presents the update form on /forreview for an existing
    # revision, including to its owner. Changes reset the review process.
    # Never submit the "accept as is" action as the owner.
    paced_submit_review(client, name, action='changes',
                        short=item['candidate_short'],long=item['candidate_long'],
                        comment='Språk- och källgranskad rättning. Separat granskning krävs.',
                        before_write=recheck_revision)
    after = client.get_review_page(name)
    after_queue = next((row for row in client.get_package_statuses()['pending_review']
                        if row['package']==name), None)
    if (after['owner'] != alias or
            sha(after['short_orig'],after['long_orig']) != item['source_sha256'] or
            candidate_sha({'candidate_short':after['short_trans'],
                           'candidate_long':after['long_trans']}) != candidate_sha(item)):
        raise RuntimeError(f'{name}: saved revision not verified')
    return {'package':name,'status':'saved','account':alias,
            'source_sha256':item['source_sha256'],
            'old_translation_sha256':item['translation_sha256'],
            'candidate_sha256':candidate_sha(item),
            'owner_before':before['owner'],'owner_after':after['owner'],
            'review_count_before':review_count(before_queue['note']),
            'review_count_after':review_count(after_queue['note']) if after_queue else None}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('qa',type=Path)
    ap.add_argument('--account',required=True,choices=('yeager','malin','axel','alma'))
    ap.add_argument('--limit',type=int,default=10)
    ap.add_argument('--package',help='Process only this package from the checked QA batch')
    ap.add_argument('--dry-run',action='store_true')
    ap.add_argument('--owner-edit',action='store_true',help='Edit an existing yeager translation without reviewing it')
    ap.add_argument('--initial-only',action='store_true',help='Only edit revisions still awaiting initial review')
    args=ap.parse_args()
    if args.owner_edit and args.account != 'yeager':
        ap.error('--owner-edit requires --account yeager')
    if not 1<=args.limit<=500: ap.error('limit must be 1..500')
    rows,batch_sha=load_qa(args.qa)
    eligible=sorted((row for row in rows if row['action']=='changes'
              and (not args.package or row['package']==args.package)),
              key=lambda row: (row.get('popcon_rank') or 2147483647, row['package']))[:args.limit]
    if args.package and not eligible:
        ap.error(f'{args.package}: no correction in QA batch')
    if args.dry_run:
        print(f'{len(eligible)} local proposals validated; no DDTSS write')
        return
    # Different entry points can discover the same batch simultaneously.
    # Keep one worker per batch, including when invoked outside the runner.
    lock_dir = Path.home() / '.local/state/ddtp-sv'
    lock_dir.mkdir(parents=True, exist_ok=True)
    batch_lock = (lock_dir / ('correction-' + args.qa.stem + '.lock')).open('a')
    try:
        fcntl.flock(batch_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(f'{args.qa.name}: correction already running', flush=True)
        return
    journal=journal_path(args.qa)
    done=existing(journal)
    pending=[item for item in eligible if (item['package'],candidate_sha(item)) not in done]
    if not pending:return
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts'/args.account
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in(args.account):
        password=getpass.getpass(f'DDTSS password for {args.account}: ')
        paced_write(client.login,args.account,password)
        del password
    for item in pending:
        try:
            result=correct_one(client,args.account,item,owner_edit=args.owner_edit,initial_only=args.initial_only)
        except (ValueError,RuntimeError,dc.DDTSSError,OSError) as exc:
            # A failed verification can follow a POST. Preserve the revision
            # for manual reconciliation and never automatically repeat it.
            result={'package':item['package'],'status':'needs_check','account':args.account,
                    'candidate_sha256':candidate_sha(item),'error':str(exc)[:300]}
        result['qa_batch_sha256']=batch_sha
        result['timestamp']=time.time()
        append(journal,result)
        print(f"{result['status']}: {item['package']}",flush=True)


if __name__=='__main__':main()
