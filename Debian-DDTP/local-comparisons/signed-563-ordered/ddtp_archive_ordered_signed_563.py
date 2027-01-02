#!/usr/bin/env python3
"""Archive exact signed-source correction 563 and ordered DDTSS receipts."""
import fcntl, hashlib, json, shutil
from ddtp_publish_reviewed_batches import ROOT, REPO, git, run, push, sync_archive
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import public_exact
from ddtp_submit_signed_corrections import signed_previous

def main():
 batch=ROOT/'DDTP-signed-qa-fixes-563.json'
 row=json.loads(batch.read_text())[0]
 signed_previous(row,batch)
 name=row['package']; source=row['source_sha256']; candidate=candidate_sha(row)
 assert sha(row['original_short'],row['original_long'])==source
 qa_path=batch.with_name(batch.stem+'-alla-granskningar.json')
 qa=json.loads(qa_path.read_text())
 assert qa['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 assert qa['rows'][0]['all_five_reports_current'] and not qa['rows'][0]['lint_errors']
 def matching(path):
  return [r for l in path.read_text().splitlines() if l.strip()
          for r in [json.loads(l)] if (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))==(name,source,candidate)]
 saves=matching(ROOT/'DDTP-signed-force-submissions.jsonl')
 reviews=matching(ROOT/'DDTP-documented-malin-reviews.jsonl')+matching(ROOT/'DDTP-assistent-ordered-reviews-001.jsonl')
 chain=[]
 for account,status,field in [('yeager','saved_verified','account'),('malin','reviewed','account'),('axel','reviewed','account'),('alma','published','account')]:
  pool=saves if account=='yeager' else reviews
  matches=[r for r in pool if r.get(field)==account and r.get('status')==status
           and (account=='yeager' or r.get('owner')=='yeager')]
  if not matches:raise ValueError('Missing '+account+' receipt')
  chain.append(max(matches,key=lambda r:r['timestamp']))
 if [r['timestamp'] for r in chain]!=sorted(r['timestamp'] for r in chain):
  raise ValueError('Receipt order differs')
 desc=chain[-1]['description_id']
 found=public_exact(name,row['original_short'],row['original_long'],row['candidate_short'],row['candidate_long'],description_ids=[desc])
 if str(found)!=str(desc):raise ValueError('Public text differs')
 with (REPO/'.ddtp-archive-publisher.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX);sync_archive()
  rel='Debian-DDTP/local-comparisons/signed-563-ordered'
  out=REPO/rel;out.mkdir(parents=True,exist_ok=False)
  for p in (batch,qa_path,ROOT/'ddtp_archive_ordered_signed_563.py'):
   shutil.copy2(p,out/p.name)
  (out/'receipts.json').write_text(json.dumps(chain,ensure_ascii=False,indent=2)+'\n')
  (out/'README.md').write_text('# ninja-build ordered correction\n\nExact DDTSS save, three ordered account receipts and public text readback verified. Signed archive inclusion requires separate verification.\n')
  (out/'manifest.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in sorted(out.iterdir()) if p.is_file()))
  run('gitleaks','dir',out,'--no-banner','--redact')
  git('add','--sparse',rel);git('commit','-m','Archive DDTP local comparisons signed 563 ordered');push()
  print('Archived ordered correction',git('rev-parse','--short','HEAD').stdout.strip())
if __name__=='__main__':main()
