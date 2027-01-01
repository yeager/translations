#!/usr/bin/env python3
"""Requeue one held revision after verifying a false literal-list mismatch."""
import json
import sqlite3
import time
from pathlib import Path
from ddtp_model_account_review import mask_identical_literal_lists,segments
from ddtp_queue_correct_worker import candidate_sha,sha

ROOT=Path(__file__).resolve().parent
def main():
 db=sqlite3.connect(ROOT/'.ddtp-offline-review/queue.sqlite3',timeout=30)
 try:
  with db:
   db.execute('BEGIN IMMEDIATE')
   rows=db.execute("SELECT source,candidate,item,evidence FROM jobs WHERE package='evolution' AND status='manual_required'").fetchall()
   if len(rows)!=1:raise ValueError('Expected one held revision')
   source,candidate,raw,evidence=rows[0]
   item=json.loads(raw);old=json.loads(evidence)
   if sha(item['original_short'],item['original_long'])!=source or candidate_sha(item)!=candidate:
    raise ValueError('Revision changed')
   if (old.get('status')!='needs_check' or old.get('model')!='qwen3-local'
       or old.get('repair_note')!='Requires manual source review'):
    raise ValueError('Unexpected hold')
   failures=[r for r in old.get('first',[]) if r.get('verdict')!='equivalent']
   if len(failures)!=1 or failures[0].get('reason')!="bogo-junk-pluginm vs bogo-junk-plugin (missing 'm' in Swedish)":
    raise ValueError('Unexpected comparison failure')
   _,names=mask_identical_literal_lists(segments(item)[failures[0]['index']])
   if 'bogo-junk-pluginm' not in names.values():raise ValueError('Literal not identical')
   history=ROOT/'DDTP-literal-list-recheck-487.json'
   with history.open('x') as f:
    json.dump(dict(package='evolution',source_sha256=source,candidate_sha256=candidate,
                   previous_evidence=old,reason='Identical literal list verified; retry semantic comparison.',
                   timestamp=time.time()),f,ensure_ascii=False,indent=2);f.write('\n')
   changed=db.execute("UPDATE jobs SET status='model_pending',evidence=?,retry=0 WHERE package='evolution' AND source=? AND candidate=? AND status='manual_required'",
        (json.dumps(dict(semantic_review_pending=True,recheck='DDTP-literal-list-recheck-487.json')),source,candidate)).rowcount
   if changed!=1:raise RuntimeError('Revision changed during requeue')
  print('Requeued exact revision for a new semantic comparison')
 finally:db.close()
if __name__=='__main__':main()
