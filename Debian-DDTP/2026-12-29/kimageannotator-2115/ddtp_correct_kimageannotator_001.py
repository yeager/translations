#!/usr/bin/env python3
"""Correct the kImageAnnotator library description as its current owner."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append,review_count
from ddtp_queue_review_corrected import canon,queue_item
from ddtp_send_parallel import validate,verify_description
from ddtp_model_account_review import compare
from ddtp_submitted_batch_index import submitted_batch_index

ROOT=Path(__file__).resolve().parent
NAME='libkimageannotator-common'
BATCH=ROOT/'DDTP-kimageannotator-correction-001.json'
LOG=ROOT/'DDTP-kimageannotator-correction-001.jsonl'
SEM=ROOT/'DDTP-kimageannotator-correction-001-semantic.json'

def main():
    if LOG.exists():raise RuntimeError('Prior attempt requires reconciliation')
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
    _,rows=submitted_batch_index(ROOT)
    prior=rows[NAME]
    page=client.get_review_page(NAME);q=queue_item(client,NAME)
    if (not q or page['owner']!='yeager' or review_count(q.get('note'))!=0
        or canon(page['short_orig'])!=canon(prior['original_short'])
        or canon(page['long_orig'])!=canon(prior['original_long'])
        or canon(page['short_trans'])!=canon(prior['candidate_short'])
        or canon(page['long_trans'])!=canon(prior['candidate_long'])
        or page['short_orig']!='Image Annotating Library (common data files)'
        or 'KImageAnnotator' not in page['short_trans']):
        raise ValueError('Live source or owner revision changed')
    row=dict(package=NAME,original_short=page['short_orig'],original_long=page['long_orig'],
        source_sha256=sha(page['short_orig'],page['long_orig']),
        translation_sha256=sha(page['short_trans'],page['long_trans']),
        candidate_short='kImageAnnotator, bibliotek för bildannotering (gemensamma datafiler)',
        candidate_long=page['long_trans'],language_checked=True,advisory_only=True)
    validate(row)
    if BATCH.exists():
        if json.loads(BATCH.read_text())!=[row]:raise ValueError('Existing batch differs')
    else:BATCH.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
    report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
    if not report.exists():
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
    qa=json.loads(report.read_text())
    if (qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest()
        or not qa['rows'][0]['all_five_reports_current'] or qa['lint_errors']
        or qa['rows'][0]['candidate_sha256']!=candidate_sha(row)):
        raise ValueError('QA differs')
    first=compare(row,'yeager');second=compare(row,'malin')
    SEM.write_text(json.dumps(dict(batch_sha256=qa['batch_sha256'],source_sha256=row['source_sha256'],
        candidate_sha256=candidate_sha(row),first=first,second=second,model='qwen3-local',
        method='two local source comparison prompts',checked_at=time.time()),
        ensure_ascii=False,indent=2)+'\n')
    if not all(x['verdict']=='equivalent' for x in first+second):
        print('Local comparison needs review; no write');return
    desc=verify_description(row,delay=15);time.sleep(15)
    base=dict(package=NAME,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
              description_id=desc,account='yeager')
    append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
    try:
        result=correct_one(client,'yeager',row,owner_edit=True,initial_only=True,
                           expected_owner='yeager',expected_review_count=0)
        append(LOG,dict(base,**result,timestamp=time.time()))
        print(NAME,result['status'],flush=True)
    except Exception as exc:
        append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
        raise

if __name__=='__main__':main()
