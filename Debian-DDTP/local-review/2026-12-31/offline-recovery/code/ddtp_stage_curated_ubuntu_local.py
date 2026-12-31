#!/usr/bin/env python3
"""Stage source-compared author drafts without claiming independent approval."""
import json,re,time
from pathlib import Path
from ddtp_batch_paths import archive_batches
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_workbench_semantic_stage import draft,stage,source_held,revision_blocked,blocked_revisions
ROOT=Path(__file__).resolve().parent

def main():
 existing=set()
 for path in archive_batches(ROOT):
  existing.update(r['package'] for r in json.loads(path.read_text()))
 blocked=blocked_revisions()
 accepted=[]
 for batch in sorted(ROOT.glob('DDTP-ubuntu-curated-advisory-[0-9][0-9][0-9].json')):
  proof=batch.with_name(batch.stem+'-source-verification.json')
  if not proof.exists():continue
  signed=json.loads(proof.read_text())['signed_sources']
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  import hashlib
  if qa['batch_sha256']!=hashlib.sha256(batch.read_bytes()).hexdigest():
   raise ValueError('Stale QA: '+batch.name)
  checks={r['package']:r for r in qa['rows']}
  for r in json.loads(batch.read_text()):
   name=r['package'];q=checks[name]
   if name in existing:continue
   if not (signed.get(name,{}).get('source_sha256')==r['source_sha256']
       and sha(r['original_short'],r['original_long'])==r['source_sha256']
       and q['candidate_sha256']==candidate_sha(r) and q['all_five_reports_current']
       and not q['lint_errors'] and r.get('local_source_comparison_note')):
    continue
   source=dict(r,status='language_review',local_short=r['candidate_short'],
      local_paragraphs=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'].strip()))
   item=draft(source)
   if not item or source_held(item) or revision_blocked(item,blocked):continue
   item.update(draft_variant='ubuntu_curated',ubuntu_sources=r.get('ubuntu_sources',[]))
   accepted.append((item,dict(manual_note=r['local_source_comparison_note'],item=item,compared_at=time.time())))
   existing.add(name)
 if accepted:stage(accepted)
 print('Locally source-compared drafts staged:',len(accepted))
if __name__=='__main__':main()
