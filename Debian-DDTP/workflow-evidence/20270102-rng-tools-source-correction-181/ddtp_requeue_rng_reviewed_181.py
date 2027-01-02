#!/usr/bin/env python3
"""Requeue three explicitly source-corrected drafts after exact five-tool QA."""
import hashlib,json,time
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL,connect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_advisory_triage import triage

NOTES={'rng-tools5': 'Clarified that the daemon uses a hardware true random number generator, rather than describing the daemon as the generator.'}

def main():
 ev=json.loads((ROOT/'DDTP-manual-hold-review-181-evidence.json').read_text())
 batch=SPOOL/ev['batch'];qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert hashlib.sha256(batch.read_bytes()).hexdigest()==ev['batch_sha256']==qa['batch_sha256']
 checks={r['package']:r for r in qa['rows']};idx=package_index();sv=signed_pairs()
 rows=json.loads(batch.read_text());assert {r['package'] for r in rows}==set(NOTES)
 db=connect()
 try:
  with db:
   for item in rows:
    name=item['package'];src=sha(item['original_short'],item['original_long']);cand=candidate_sha(item);q=checks[name]
    assert src==item['source_sha256']==q['source_sha256'] and cand==q['candidate_sha256']
    assert q['all_five_reports_current'] and not q['lint_errors']
    assert item['description_md5'] in idx.get(name,set()) and item['description_md5'] not in sv
    validate(item);assert not structure_issues(item['original_long'],item['candidate_long'])
    assert not issues(item) and not triage(item)['issues']
    previous=db.execute("SELECT candidate,evidence,release FROM jobs WHERE package=? AND source=? AND status='assistant_compared'",(name,src)).fetchall()
    assert len(previous)==1,(name,previous)
    old,old_ev,release=previous[0]
    assert old!=cand and not db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',(name,src,cand)).fetchone()
    evidence=dict(package=name,source_sha256=src,candidate_sha256=cand,
       status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,
       manual_note=NOTES[name],item=item,qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')),
       previous_candidate_sha256=old)
    n=db.execute("UPDATE jobs SET status='superseded',retry=0 WHERE package=? AND source=? AND candidate=? AND status='assistant_compared'",(name,src,old)).rowcount
    assert n==1
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence,retry) VALUES(?,?,?,?,?,?,'assistant_compared',?,0)",
       (name,src,cand,item['popcon_rank'],release,json.dumps(item,ensure_ascii=False),json.dumps(evidence,ensure_ascii=False)))
  print('Requeued',len(rows),'exact QA-checked revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':
 from ddtp_comparison_locks import comparison_group_lock
 db=connect()
 try:
  row=db.execute("select source,candidate,item from jobs where package='rng-tools5' and status='assistant_compared'").fetchone()
  assert row
  jobs=[(0,('malin','rng-tools5',row[0],row[1]),json.loads(row[2]))]
  with comparison_group_lock(jobs,'malin') as locked:
   if len(locked)!=1:raise SystemExit('Revision locked; deferred')
   main()
 finally:db.close()
