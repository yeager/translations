#!/usr/bin/env python3
"""Reconcile expired dashboard leases from exact local write/review journals."""
import argparse,json,time
from pathlib import Path
import ddtp_dashboard as dashboard
from ddtp_queue_correct_worker import candidate_sha
ROOT=Path(__file__).resolve().parent

def proof_indexes(submissions, reviews):
 """Index successful receipts once before taking the dashboard write lock."""
 submitted={}
 reviewed={}
 for row in submissions:
  if row.get('status')=='saved_verified':
   key=(row.get('package'),row.get('source_sha256'),row.get('candidate_sha256'),row.get('description_id'))
   submitted[key]=row
 for row in reviews:
  if row.get('status') in ('reviewed','published'):
   key=(row.get('package'),row.get('source_sha256'),row.get('candidate_sha256'),row.get('account'))
   reviewed[key]=row
 return submitted,reviewed

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--apply',action='store_true')
 a=ap.parse_args()
 def records(name):
  p=ROOT/name
  return list(map(json.loads,p.read_text().splitlines())) if p.exists() else []
 submissions=records('DDTP-archive-yeager-submissions.jsonl')
 reviews=records('DDTP-separate-malin-reviews.jsonl')+records('DDTP-additional-reviews.jsonl')
 submitted,reviewed=proof_indexes(submissions,reviews)
 db=dashboard.connect()
 try:
  db.execute('BEGIN IMMEDIATE')
  now=time.time()
  rows=db.execute("""SELECT * FROM jobs WHERE (state='leased' AND lease_until<?)
    OR (state='needs_check' AND result LIKE '%expired_lease_requires_reconciliation%')""",(now,)).fetchall()
  for row in rows:
   p=json.loads(row['payload'])
   if not p.get('candidate_short') or not p.get('candidate_long'):continue
   name=row['package'];source=p.get('source_sha256');candidate=candidate_sha(p)
   stage=row['stage'];account=stage.removeprefix('review_')
   proof=None
   if stage=='submit':
    proof=submitted.get((name,source,candidate,p.get('description_id')))
   elif stage.startswith('review_'):
    proof=reviewed.get((name,source,candidate,account))
   if not proof and row['state']=='needs_check':continue
   prior=json.loads(row['result'] or '{}')
   state='done' if proof else 'needs_check'
   result=dict(reason='exact_journal_reconciliation' if proof else 'expired_lease_requires_reconciliation',
               previous_worker=row['worker'] or prior.get('previous_worker'),
               expired_at=row['lease_until'] or prior.get('expired_at'),
               source_sha256=source,candidate_sha256=candidate)
   if proof:result['verified_status']=proof['status']
   print(row['id'],name,stage,state,flush=True)
   if a.apply:
    db.execute("""UPDATE jobs SET state=?,result=?,worker=NULL,lease_token=NULL,lease_until=NULL,
       updated_at=? WHERE id=? AND state=?""",
       (state,json.dumps(result),now,row['id'],row['state']))
  db.execute('COMMIT' if a.apply else 'ROLLBACK')
 finally:db.close()
if __name__=='__main__':main()
