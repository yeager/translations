#!/usr/bin/env python3
"""Compare paragraph fixes in bounded groups, saving evidence after each group."""
import hashlib,json,time
from pathlib import Path
from ddtp_workbench_semantic_stage import compare_draft_group,draft_groups
from ddtp_queue_correct_worker import candidate_sha,sha
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-signed-qa-fixes-035.json'
OUT=ROOT/'DDTP-signed-qa-fixes-035-semantic.json'

def main():
 raw=BATCH.read_bytes()
 report=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
 digest=hashlib.sha256(raw).hexdigest()
 if report['batch_sha256']!=digest:raise ValueError('Stale QA')
 checks={r['package']:r for r in report['rows']}
 pre={r['package']:r for r in json.loads((ROOT/'DDTP-signed-fixes-035-live-preflight.json').read_text())}
 jobs=[]
 skipped=[]
 for row in json.loads(raw):
  q=checks[row['package']]
  if (sha(row['original_short'],row['original_long'])!=row['source_sha256']
      or q['candidate_sha256']!=candidate_sha(row) or not q['all_five_reports_current']
      or q['lint_errors']):raise ValueError('Invalid QA')
  if pre.get(row['package'],{}).get('state')=='pending_different':
   skipped.append(dict(package=row['package'],source_sha256=row['source_sha256'],
                       candidate_sha256=candidate_sha(row),status='already_pending'))
  else:
   jobs.append((row,BATCH.name))
 results=list(skipped)
 write_json(OUT,dict(batch_sha256=digest,model='qwen3-local',advisory_only=True,rows=results))
 for group in draft_groups(jobs):
  results.extend(compare_draft_group(group))
  write_json(OUT,dict(batch_sha256=digest,model='qwen3-local',advisory_only=True,rows=results))
  print('Compared',len(results)-len(skipped),'of',len(jobs),'pending skipped',len(skipped),flush=True)

if __name__=='__main__':main()
