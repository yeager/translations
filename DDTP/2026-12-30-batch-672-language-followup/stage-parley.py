"""Stage the reviewed Parley correction without replaying or editing prior writes."""
import fcntl,hashlib,json,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
here=pathlib.Path(__file__).resolve().parent
reference=json.loads((here/'batch-reference.json').read_text())
oldfile=root/reference['batch']
assert hashlib.sha256(oldfile.read_bytes()).hexdigest()==reference['sha256']
old=next(r for r in json.loads(oldfile.read_text()) if r['package']=='parley')
row=next(r for r in json.loads((here/'proposals.json').read_text()) if r['package']=='parley')
assert sha(row['original_short'],row['original_long'])==old['source_sha256']==row['source_sha256']
assert row['previous_sha256']==candidate_sha(old)!=candidate_sha(row)
validate(row)
assert not structure_issues(row['original_long'],row['candidate_long'])
assert not issues(row)
batch=root/'DDTP-archive-yeager-reviewed-899.json'
qa=batch.with_name(batch.stem+'-alla-granskningar.json')
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 with (root/'.ddtp-independent-evidence.lock').open('a') as evidence_lock:
  fcntl.flock(evidence_lock,fcntl.LOCK_EX)
  manifest_path=root/'DDTP-archive-replacements.json'
  evidence_path=root/'DDTP-separate-language-reviews.json'
  manifest=json.loads(manifest_path.read_text())
  evidence=json.loads(evidence_path.read_text())
  assert 'parley' not in manifest
  history=root/'DDTP-archive-yeager-submissions.jsonl'
  assert not history.exists() or not any(json.loads(l).get('package')=='parley' for l in history.read_text().splitlines() if l.strip())
  assert not batch.exists() and not qa.exists()
  matches=[]
  from ddtp_batch_paths import archive_batches
  for p in archive_batches(root):
   matches.extend(p.name for r in json.loads(p.read_text()) if r['package']=='parley')
  assert matches==[oldfile.name],matches
  row['review_note']='Källjämförelse: flash cards i språkinlärning betyder gloskort.'
  row['review_stage']='yeager_local'
  row['language_checked']=True
  row['second_pass_checked']=False
  with batch.open('x') as out:json.dump([row],out,ensure_ascii=False,indent=2);out.write('\n')
  subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(batch)],cwd=root,check=True)
  report=json.loads(qa.read_text())
  assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
  assert report['all_five_reports_current']==1 and report['lint_errors']==0
  manifest['parley']=dict(old_batch=oldfile.name,old_source_sha256=old['source_sha256'],
    old_candidate_sha256=candidate_sha(old),source_sha256=row['source_sha256'],
    new_candidate_sha256=candidate_sha(row),note=row['review_note'])
  evidence=[e for e in evidence if e['package']!='parley']
  evidence.append(dict(package='parley',source_sha256=row['source_sha256'],
    candidate_sha256=candidate_sha(row),batch=batch.name,
    review_method='local_assistant_source_comparison',review_note=row['review_note']))
  write_json(manifest_path,manifest)
  write_json(evidence_path,evidence)
print('Staged',batch.name,'with current five-tool QA; no network write performed')
