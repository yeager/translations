#!/usr/bin/env python3
"""Export a hash-bound DDTP batch with local QA and save receipts."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha

ROOT=Path(__file__).resolve().parent

def key(row):
 return tuple(row.get(k) for k in ('package','source_sha256','candidate_sha256'))

def valid_comparison(row, record):
 count=2+len(re.findall(r'\n[ \t]*\.[ \t]*\n',row['original_long'].strip()))
 return (record.get('status')=='compared' and record.get('model')=='qwen3-local'
  and record.get('protocol')=='yeager-malin-source-v1'
  and all(isinstance(record.get(k),list) and len(record[k])==count
    and all(s.get('index')==i and s.get('verdict')=='equivalent'
            and isinstance(s.get('reason'),str) and s['reason'].strip()
            for i,s in enumerate(record[k])) for k in ('first','second')))

def offline_comparison(row):
 """Read the exact staged local comparison without claiming account approval."""
 import sqlite3
 from contextlib import closing
 from ddtp_workbench_semantic_stage import comparison_metadata
 path=ROOT/'.ddtp-offline-review/queue.sqlite3'
 identity=(row['package'],row['source_sha256'],candidate_sha(row))
 try:
  with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as db:
   found=db.execute("SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=? AND status='staged'",identity).fetchone()
  if not found:return None
  entry=json.loads(found[0])
  if (key(entry)!=identity or not comparison_metadata(entry)['second_pass_checked']
      or candidate_sha(entry['item'])!=identity[2]
      or sha(entry['item']['original_short'],entry['item']['original_long'])!=identity[1]):
   return None
  return {k:entry[k] for k in ('status','model','protocol','first','second','compared_at') if k in entry}
 except (OSError,sqlite3.Error,ValueError,KeyError,TypeError):
  return None


def lines(path):
 with path.open() as stream:
  for line in stream:
   if line.strip():
    try:yield json.loads(line)
    except ValueError:break

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--batch',required=True)
 p.add_argument('--output',type=Path,required=True)
 a=p.parse_args()
 if not re.fullmatch(r'\d{3,6}',a.batch):p.error('Invalid batch number')
 batch=ROOT/f'DDTP-archive-yeager-reviewed-{a.batch}.json'
 raw=batch.read_bytes()
 qa_path=batch.with_name(batch.stem+'-alla-granskningar.json')
 qa=json.loads(qa_path.read_text())
 if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
 checks={r['package']:r for r in qa['rows']}
 from ddtp_surface_language import issues as surface_issues
 from ddtp_package_flags import blocked_revisions
 blocked=blocked_revisions()
 comparisons={}
 for r in lines(ROOT/'DDTP-workbench-semantic-results.jsonl'):
  if r.get('status')=='withdrawn':comparisons.pop(key(r),None)
  elif r.get('status')=='compared':comparisons[key(r)]=r
 manual={}
 for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text()):
  if (r.get('batch')==batch.name and r.get('review_method')=='local_assistant_source_comparison'
      and r.get('review_note')):
   manual[key(r)]=r
 receipts={key(r):r for r in lines(ROOT/'DDTP-archive-yeager-submissions.jsonl')
           if r.get('status')=='saved_verified'}
 evidence=[]
 for row in json.loads(raw):
  k=(row['package'],row['source_sha256'],candidate_sha(row))
  check=checks[row['package']]; comp=comparisons.get(k,{}); receipt=receipts.get(k,{})
  comparison=None
  if valid_comparison(row,comp):
   comparison={n:comp[n] for n in ('status','model','protocol','first','second','compared_at')}
  elif k in manual:
   comparison={n:manual[k].get(n) for n in ('review_method','review_note','compared_at')}
  else:
   comparison=offline_comparison(row)
  if (sha(row['original_short'],row['original_long'])!=k[1]
      or key(check)!=k or not check.get('all_five_reports_current') or check.get('lint_errors')
      or surface_issues(row) or k in blocked
      or not comparison or receipt.get('live_candidate_sha256')!=k[2]
      or not receipt.get('description_id')):
   raise ValueError('Incomplete evidence: '+row['package'])
  evidence.append(dict(package=k[0],source_sha256=k[1],candidate_sha256=k[2],
   comparison=comparison,
   receipt={n:receipt[n] for n in ('status','description_id','timestamp','source_sha256',
                                    'candidate_sha256','live_candidate_sha256')}))
 a.output.mkdir(parents=True,exist_ok=False)
 for path in ROOT.glob(batch.stem+'*'):
  if path.is_file() and (path==batch or path==qa_path or path.name in
    {batch.stem+'-l10n-lint.json',batch.stem+'-terminologi.sources.json',
     batch.stem+'-terminologi.jsonl',batch.stem+'.sprakcheck.jsonl'}):
   shutil.copy2(path,a.output/path.name)
 (a.output/'evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
 print('Exported',len(evidence),'verified saves to',a.output)
if __name__=='__main__':main()
