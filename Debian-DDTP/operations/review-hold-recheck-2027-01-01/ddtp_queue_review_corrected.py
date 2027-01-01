#!/usr/bin/env python3
"""Review corrected QA queue revisions; Malin must review first."""

import argparse
import fcntl
import getpass
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

from ddtp_language_pass import require_language_pass
from ddtp_server_format import live_candidate_matches
from ddtp_write_gate import paced_write, paced_submit_review, _documented_decision
from ddtp_structure_gate import structure_issues
from ddtp_send_parallel import source_form_matches
from ddtp_queue_correct_worker import load_qa, candidate_sha, journal_path, sha

ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'ddtp-translate-kallkod'/'src'))
import ddtp_translate.ddtss_client as dc


def identity(item):
    return hashlib.sha256((item['source_sha256']+'\n'+item['candidate_short']+
                           '\n'+item['candidate_long']).encode()).hexdigest()


def review_journal(qa,account):
    return qa.with_name(qa.stem+f'.{account}.corrected-reviews.jsonl')


def append(path,row):
    with path.open('a',encoding='utf-8') as out:
        out.write(json.dumps(row,ensure_ascii=False)+'\n')
        out.flush();os.fsync(out.fileno())


def records(path):
    if not path.exists():return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]



def canon(text):
    paragraphs=re.split(r'\n[ \t]*\.[ \t]*\n',text.replace('\r\n','\n').strip())
    return tuple(' '.join(part.split()) for part in paragraphs)


def public_exact(package,source_short,source_long,candidate_short,candidate_long,read_interval=10,
                 description_ids=None):
    last_read=0.0
    def read_url(url):
        nonlocal last_read
        wait=last_read+read_interval-time.monotonic()
        if wait>0:time.sleep(wait)
        try:
            with urllib.request.urlopen(url,timeout=30) as response:
                return response.read().decode('utf-8','replace')
        finally:
            last_read=time.monotonic()
    if description_ids is None:
        listing=read_url('https://ddtp.debian.org/ddt.cgi?package='+package)
        ids=list(dict.fromkeys(re.findall(r'ddt\.cgi\?desc_id=(\d+)',listing)))
    else:
        ids=list(dict.fromkeys(str(int(i)) for i in description_ids if int(i)>0))
    for desc_id in ids:
        body=read_url('https://ddtp.debian.org/ddt.cgi?desc_id='+desc_id+'&language=sv')
        english=re.search(r'<pre>\s*Source:.*?Description: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
        swedish=re.search(r'<pre>\s*Description-sv: ([^\n]*)\n(.*?)\n</pre>',body,re.S)
        if not english or not swedish:continue
        clean=lambda value:html.unescape(re.sub(r'<[^>]+>','',value))
        if (canon(clean(english.group(1)))==canon(source_short)
            and canon(clean(english.group(2)))==canon(source_long)
            and canon(clean(swedish.group(1)))==canon(candidate_short)
            and canon(clean(swedish.group(2)))==canon(candidate_long)):
            return int(desc_id)
    return None


def queue_item(client,name):
    return next((row for row in client.get_package_statuses()['pending_review']
                 if row['package']==name),None)


def count(note):
    match=re.search(r'\bhad (\d+)\b',note or '')
    return int(match.group(1)) if match else 0


def require_unheld_revision(item):
    """Check current holds again immediately before a review is posted."""
    from ddtp_package_flags import blocked_revisions
    if (item['package'], item.get('source_sha256'), candidate_sha(item)) in blocked_revisions():
        raise ValueError(f"{item['package']}: revision held for source comparison")


def review_one(client,account,item,source,queue_snapshot=None,expected_owner=None,description_ids=None,
               review_comment='', before_post=None):
    from ddtp_write_gate import human_review_authorized
    if account in ('axel', 'alma') and not human_review_authorized(
            item['package'], account, item['source_sha256'], candidate_sha(item)):
        from ddtp_account_language_pass import load_passes, account_pass
        if not account_pass(load_passes(), account, item, candidate_sha(item)):
            raise ValueError(f"{item['package']}: separate {account} source comparison missing")
    from ddtp_content_scope import requires_scope_review
    if requires_scope_review(source.get('original_short'),source.get('original_long')):
        raise ValueError('Description requires scope review')
    name=item['package']
    require_unheld_revision(item)
    if structure_issues(source['original_long'],item['candidate_long']):
        raise ValueError(f'{name}: list structure requires review')
    before_queue=(queue_snapshot if queue_snapshot is not None and queue_snapshot.get('package')==name
                  else queue_item(client,name))
    if not before_queue:
        desc_id=public_exact(name,source['original_short'],source['original_long'],
                             item['candidate_short'],item['candidate_long'],
                             description_ids=description_ids)
        if desc_id:return {'status':'already_public','description_id':desc_id}
        raise ValueError(f'{name}: no current review queue item and public text differs')
    documented = _documented_decision.get() or {}
    documented_ok = (documented.get('package') == name and documented.get('account') == account
                     and documented.get('source_sha256') == item['source_sha256']
                     and documented.get('candidate_sha256') == candidate_sha(item))
    if documented_ok or human_review_authorized(name, account, item['source_sha256'], candidate_sha(item)):
        expected = {'malin': 0, 'axel': 1, 'alma': 2}[account]
        if count(before_queue.get('note')) != expected:
            raise ValueError(f'{name}: review count changed; inspect the revision manually')
    if sha(source['original_short'],source['original_long'])!=item['source_sha256']:
        raise ValueError(f'{name}: local source hash differs')
    def source_matches(page):
        return (source_form_matches(page['short_orig'],source['original_short'])
                and source_form_matches(page['long_orig'],source['original_long']))
    page=client.get_review_page(name)
    if expected_owner is not None and page['owner']!=expected_owner:
        raise ValueError(f'{name}: revision owner changed')
    if page['owner']==account:raise ValueError(f'{name}: account owns revision')
    if (not source_matches(page)
        or not live_candidate_matches(item,page)):
        raise ValueError(f'{name}: current DDTSS revision differs')
    if before_queue['reviewed_by_you']:
        return {'status':'reviewed','owner':page['owner'],
                'review_count_after':count(before_queue['note']),
                'verified_existing_review':True}

    def recheck_revision():
        require_unheld_revision(item)
        live=client.get_review_page(name)
        if (live['owner']!=page['owner']
            or not source_matches(live)
            or not live_candidate_matches(item,live)):
            raise ValueError(f'{name}: revision changed immediately before review')
        if before_post is not None:
            before_post()
    try:
        # This caller verifies the exact revision and queue result itself.
        paced_submit_review(client,name,action='accept',comment=review_comment,before_write=recheck_revision,
                            review_identity=(account,item['source_sha256'],candidate_sha(item)),
                            queue_snapshot=before_queue,verify_result=False)
    except dc.DDTSSError as exc:
        if 'Review was not recorded' not in str(exc):raise
        # Verify the queue after the request; never retry the POST.
    after_queue=queue_item(client,name)
    if after_queue:
        # Another account can advance the count while our request is in flight.
        # Only the account-specific marker establishes this account's review.
        if not after_queue['reviewed_by_you']:
            raise RuntimeError(f'{name}: review by this account was not confirmed')
        after=client.get_review_page(name)
        if (not source_matches(after)
            or not live_candidate_matches(item,after)):
            raise RuntimeError(f'{name}: text changed after review')
        return {'status':'reviewed','review_count_before':count(before_queue['note']),
                'review_count_after':count(after_queue['note']),'owner':after['owner']}
    desc_id=public_exact(name,source['original_short'],source['original_long'],
                         item['candidate_short'],item['candidate_long'],
                         description_ids=description_ids)
    if not desc_id:raise RuntimeError(f'{name}: absent from queue, public text not exact')
    return {'status':'published','description_id':desc_id,
            'review_count_before':count(before_queue['note']),'owner':page['owner']}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('qa',type=Path)
    ap.add_argument('--account',required=True,choices=('malin','yeager','axel','alma'))
    ap.add_argument('--limit',type=int,default=10)
    ap.add_argument('--package')
    ap.add_argument('--dry-run',action='store_true')
    args=ap.parse_args()
    if not 1<=args.limit<=500:ap.error('limit must be 1..500')
    if not args.dry_run:
        lock_dir=Path.home()/'.local/state/ddtp-sv'
        lock_dir.mkdir(parents=True,exist_ok=True)
        review_lock=(lock_dir/f'review-{args.qa.stem}-{args.account}.lock').open('a')
        try:
            fcntl.flock(review_lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print(f'{args.qa.name}: review already running for {args.account}',flush=True)
            return
    rows,_=load_qa(args.qa)
    sources={x['package']:x for x in json.loads(args.qa.with_name(args.qa.stem+'-tool-input.json').read_text())}
    corrections={r['package']:r for r in records(journal_path(args.qa)) if r.get('status')=='saved'}
    own=review_journal(args.qa,args.account)
    done={(r['package'],r['review_identity']) for r in records(own)}
    malin={(r['package'],r['review_identity']) for r in records(review_journal(args.qa,'malin'))
           if r.get('status') in ('reviewed','published')}
    eligible=[]
    for item in rows:
        if item['action']!='changes':continue
        if args.package and item['package']!=args.package:continue
        token=identity(item)
        correction=corrections.get(item['package'])
        if not correction or correction.get('candidate_sha256')!=candidate_sha(item):continue
        if correction.get('owner_after')==args.account:continue
        if args.account!='malin' and (item['package'],token) not in malin:continue
        if (item['package'],token) in done:continue
        try:
            require_language_pass(args.qa,item,for_approval=True)
        except ValueError:
            continue
        eligible.append(item)
    if args.dry_run:
        print(f'{min(len(eligible),args.limit)} corrected revisions eligible for {args.account}; no DDTSS write')
        return
    if not eligible:return
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts'/args.account
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in(args.account):
        password=getpass.getpass(f'DDTSS password for {args.account}: ')
        paced_write(client.login,args.account,password)
        del password
    for item in eligible[:args.limit]:
        try:
            outcome=review_one(client,args.account,item,sources[item['package']])
        except (ValueError,RuntimeError,dc.DDTSSError,OSError) as exc:
            print(f"{args.account}: {item['package']} needs check: {exc}",flush=True)
            continue
        record={'package':item['package'],'review_identity':identity(item),
                'account':args.account,'source_sha256':item['source_sha256'],
                'candidate_sha256':candidate_sha(item),'timestamp':time.time(),**outcome}
        append(own,record)
        print(f"{args.account}: {item['package']} {outcome['status']}",flush=True)


if __name__=='__main__':main()
