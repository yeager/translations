#!/usr/bin/env python3
"""Recover the interrupted local-only staging transaction for batch 1491."""
import fcntl,hashlib,json,time,re
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import draft,EVIDENCE
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
batch=root/'DDTP-archive-yeager-reviewed-1491.json'
raw=batch.read_bytes()
qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
original={}
for path in root.glob('DDTP-ubuntu-curated-advisory-[0-9][0-9][0-9].json'):
 for r in json.loads(path.read_text()):
  source=dict(r,status='language_review',local_short=r['candidate_short'],
      local_paragraphs=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'].strip()))
  item=draft(source)
  if item:original[r['package']]=(item,r['local_source_comparison_note'])
checks={r['package']:r for r in qa['rows']}
new=[]
for r in json.loads(raw):
 name=r['package'];item,note=original[name];q=checks[name]
 assert r['source_sha256']==item['source_sha256']
 assert candidate_sha(r)==candidate_sha(item)==q['candidate_sha256']
 assert q['all_five_reports_current'] and not q['lint_errors'] and r['review_note']==note
 assert r.get('independent_account_review') is False
 new.append(dict(batch=batch.name,package=name,source_sha256=r['source_sha256'],
    candidate_sha256=candidate_sha(r),review_method='local_assistant_source_comparison',
    review_note=note,compared_at=time.time()))
with (root/'.ddtp-independent-evidence.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 existing=json.loads(EVIDENCE.read_text())
 for r in new:
  old=[x for x in existing if x['package']==r['package']]
  assert all(x['source_sha256']==r['source_sha256'] and x['candidate_sha256']==r['candidate_sha256'] for x in old)
  if not old:existing.append(r)
 write_json(EVIDENCE,existing)
print('Recovered local evidence for',len(new),'drafts')
