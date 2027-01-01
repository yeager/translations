#!/usr/bin/env python3
"""Submit reviewed corrections only while the exact published text still matches."""
import fcntl
import argparse
import hashlib
import json
import re
import time
from pathlib import Path

from ddtp_content_scope import requires_scope_review
from ddtp_published_038_corrections import compatible_fetched
from ddtp_queue_correct_worker import dc, candidate_sha, append
from ddtp_queue_review_corrected import canon, public_exact, queue_item
from ddtp_send_parallel import verify_description, form_text_matches, validate
from ddtp_structure_gate import structure_issues
from ddtp_write_gate import paced_write

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-signed-qa-fixes-035.json'
LOG=ROOT/'DDTP-signed-qa-fixes-035-save-receipts.jsonl'
BASE='https://ddtp.debian.org/ddtss/index.cgi/sv'

def main():
    from ddtp_workbench_semantic_stage import comparison_metadata
    semantic=json.loads((ROOT/'DDTP-signed-qa-fixes-035-semantic.json').read_text())
    preflight=json.loads((ROOT/'DDTP-signed-fixes-035-live-preflight.json').read_text())
    allowed={r['package']:(r['source_sha256'],r['candidate_sha256']) for r in semantic['rows']
             if comparison_metadata(r)['second_pass_checked']}
    pre={r['package']:r for r in preflight}
    raw=BATCH.read_bytes()
    if semantic['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale comparison')
    report=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
    if report['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
    checks={r['package']:r for r in report['rows']}
    latest={r['package']:r for r in map(json.loads,LOG.read_text().splitlines())} if LOG.exists() else {}
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
    for row in json.loads(raw):
        name=row['package'];q=checks[name];cand=candidate_sha(row)
        if (allowed.get(name)!=(row['source_sha256'],cand)
            or pre.get(name,{}).get('proposed_sha256')!=cand
            or pre.get(name,{}).get('state')!='not_in_review_queue'):
            continue
        if name in latest:continue
        validate(row)
        if (q['source_sha256']!=row['source_sha256'] or q['candidate_sha256']!=cand
            or not q['all_five_reports_current'] or q['lint_errors']
            or requires_scope_review(row['original_short'],row['original_long'])
            or structure_issues(row['original_long'],row['candidate_long'])):
            raise ValueError(f'{name}: QA differs')
        with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
            deadline=time.monotonic()+900
            while True:
                try:
                    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic()>=deadline:
                        print(name,'owner writer busy; deferred',flush=True)
                        break
                    time.sleep(5)
            if time.monotonic()>=deadline:continue
            base=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=cand)
            started=False
            try:
                desc=verify_description(row,delay=5)
                if queue_item(client,name):
                    print(name,'already in review; deferred',flush=True);continue
                # The original candidate is retained separately in the signed inventory.
                prior=originals[name]
                found=public_exact(name,row['original_short'],row['original_long'],
                    prior['candidate_short'],prior['candidate_long'],read_interval=15,description_ids=[desc])
                if found!=desc:
                    print(name,'public revision changed; deferred',flush=True);continue
                time.sleep(15)
                append(LOG,dict(base,status='fetch_started',description_id=desc,timestamp=time.time()))
                started=True
                status,body=paced_write(client._request,BASE+'/fetch',
                    data={'package':str(desc),'force':'yes'})
                client._check_error(body)
                if status!=200 or f'Fetched {name} successfully' not in body:
                    raise RuntimeError('Fetch uncertain')
                time.sleep(10)
                status,body=client._request(f'{BASE}/translate/{name}')
                client._check_error(body)
                fid=re.search(r'<li><tt># Description-id:\s*(\d+)</tt></li>',body)
                es=re.search(r'<h5>Short description</h5>.*?Untranslated:.*?<tt>(.*?)</tt>',body,re.S)
                el=re.search(r'<pre\s+id="ddtss-english-long"[^>]*>(.*?)</pre>',body,re.S)
                parsed=client._parse_translate_page(body,name)
                if (status!=200 or not fid or int(fid[1])!=desc or not es or not el
                    or not form_text_matches(es[1],row['original_short'])
                    or not form_text_matches(el[1],row['original_long'])
                    or not compatible_fetched(parsed,prior,row)):
                    raise ValueError('Fetched form differs')
                append(LOG,dict(base,status='submit_started',description_id=desc,timestamp=time.time()))
                status,body=paced_write(client._request,f'{BASE}/translate/{name}',
                    data={'short':row['candidate_short'],'long':row['candidate_long'],
                          'comment':'','submit':'Submit','_charset_':'UTF-8'},multipart=True)
                client._check_error(body)
                if status!=200:raise RuntimeError('Submit uncertain')
                time.sleep(10)
                page=client.get_review_page(name)
                if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(row['original_short'])
                    or canon(page['long_orig'])!=canon(row['original_long'])
                    or canon(page['short_trans'])!=canon(row['candidate_short'])
                    or canon(page['long_trans'])!=canon(row['candidate_long'])):
                    raise ValueError('Saved revision differs')
                append(LOG,dict(base,status='saved_verified',description_id=desc,timestamp=time.time()))
                print(name,'saved_verified',flush=True)
            except Exception as exc:
                if started:
                    append(LOG,dict(base,status='needs_check',error=str(exc)[:250],timestamp=time.time()))
                print(name,'needs_check' if started else 'read_deferred',str(exc)[:160],flush=True)
            time.sleep(15)


if __name__=='__main__':
    originals={}
    for row in json.loads(BATCH.read_text()):
        inventory=ROOT/'.ddtp-signed-qa'/row['release_sha256']/row['signed_inventory']
        raw=inventory.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=row['signed_inventory_sha256']:
            raise ValueError('Signed inventory changed')
        original=next(r for r in json.loads(raw) if r['package']==row['package'])
        if candidate_sha(original)!=row['previous_sha256']:raise ValueError('Prior revision changed')
        originals[row['package']]=original
    main()
