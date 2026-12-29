#!/usr/bin/env python3
"""Correct one verified owner revision after local source comparison."""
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

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-formcard-correction-001.json'
LOG=ROOT/'DDTP-formcard-correction-001.jsonl'
SEM=ROOT/'DDTP-formcard-correction-001-semantic.json'
NAME='qml6-module-org-kde-kirigamiaddons-formcard'

def prepare():
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
    source=__import__('sqlite3').connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
    evidence=json.loads(source.execute("SELECT evidence FROM comparisons WHERE package=? AND verdict='needs_check'",
                                      (NAME,)).fetchone()[0])['snapshot']
    page=client.get_review_page(NAME);q=queue_item(client,NAME)
    if (not q or page['owner']!='yeager' or review_count(q.get('note'))!=0
        or canon(page['short_orig'])!=canon(evidence['original_short'])
        or canon(page['long_orig'])!=canon(evidence['original_long'])
        or canon(page['short_trans'])!=canon(evidence['candidate_short'])
        or canon(page['long_trans'])!=canon(evidence['candidate_long'])):
        raise ValueError('Live source, owner, or revision changed')
    if page['short_orig']!='formcard module for QML' or 'treeview QML module' not in page['long_orig']:
        raise ValueError('Unexpected source')
    row=dict(package=NAME,original_short=page['short_orig'],original_long=page['long_orig'],
        source_sha256=sha(page['short_orig'],page['long_orig']),
        translation_sha256=sha(page['short_trans'],page['long_trans']),
        candidate_short='formcard-modul för QML',
        candidate_long=' Detta paket innehåller QML-modulen treeview. Det är en QML-modul som vid\n körning tillhandahåller verktyg för formcard.',
        language_checked=True,advisory_only=True)
    validate(row)
    if BATCH.exists():
        if json.loads(BATCH.read_text())!=[row]:raise ValueError('Existing batch differs')
    else:BATCH.write_text(json.dumps([row],ensure_ascii=False,indent=2)+'\n')
    return row,client

def main():
    if LOG.exists():raise RuntimeError('Prior attempt requires reconciliation; no automatic retry')
    row,client=prepare()
    report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
    if not report.exists():
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
    qa=json.loads(report.read_text())
    if (qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest()
        or not qa['rows'][0]['all_five_reports_current'] or qa['lint_errors']
        or qa['rows'][0]['candidate_sha256']!=candidate_sha(row)):
        raise ValueError('QA differs')
    first=compare(row,'yeager');second=compare(row,'malin')
    evidence=dict(batch_sha256=qa['batch_sha256'],source_sha256=row['source_sha256'],
        candidate_sha256=candidate_sha(row),first=first,second=second,model='qwen3-local',
        method='two local source comparison prompts',checked_at=time.time())
    SEM.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
    if not all(x['verdict']=='equivalent' for x in first+second):
        print('Local comparison needs review; no write');return
    desc=verify_description(row,delay=15)
    time.sleep(15)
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
