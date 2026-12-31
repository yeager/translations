import json,fcntl,time,subprocess,hashlib,os
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_structure_gate import structure_issues
root=Path.cwd()
target=root/'DDTP-archive-yeager-reviewed-900002.json'
batches=['037','038']
rows=[r for n in batches for r in json.loads((root/f'DDTP-ubuntu-proposals-{n}.json').read_text())]
notes={r['package']:r['review_note'] for r in rows}
assert len(rows)==19
live={r['package']:r for r in json.loads((root/'DDTP-ubuntu-live-preflight-037-038.json').read_text())}
for r in rows:
 assert sha(r['original_short'],r['original_long'])==r['source_sha256']
 assert candidate_sha(r)==r['candidate_sha256'] and not structure_issues(r['original_long'],r['candidate_long'])
 assert live[r['package']]['source_live_exact']
 r.update(live_source_checked=True,review_stage='local_assistant_source_comparison',review_note=notes[r['package']])
if target.exists():raise RuntimeError('Batch already exists')
target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
subprocess.run(['python3','ddtp_alla_granskningar.py',target.name],check=True)
qa=json.loads(target.with_name(target.stem+'-alla-granskningar.json').read_text())
assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 with (root/'.ddtp-independent-evidence.lock').open('a') as el:
  fcntl.flock(el,fcntl.LOCK_EX)
  path=root/'DDTP-separate-language-reviews.json'
  evidence=json.loads(path.read_text())
  for r in rows:
   assert not any(e.get('package')==r['package'] and e.get('source_sha256')==r['source_sha256'] for e in evidence)
   evidence.append(dict(batch=target.name,package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(r),review_method='local_assistant_source_comparison',review_note=notes[r['package']],compared_at=time.time()))
  tmp=path.with_suffix('.stage');tmp.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n');os.chmod(tmp,0o600);os.replace(tmp,path)
print('Staged',len(rows),'source comparisons; no account approvals recorded')
