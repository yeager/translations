#!/usr/bin/env python3
"""Stage the hash-bound Ubuntu-derived correction after two local comparisons."""
import fcntl
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,append,stage,source_held

def main():
 with (ROOT/'.ddtp-workbench-semantic.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  e=json.loads((ROOT/'DDTP-encode-locale-comparison-001.json').read_text())
  r=json.loads((ROOT/'DDTP-encode-locale-proposal-001.json').read_text())[0]
  if source_held(r):
   print('Source held; no staging');return
  q=json.loads((ROOT/'DDTP-encode-locale-proposal-001-alla-granskningar.json').read_text())['rows'][0]
  if (e.get('status')!='compared' or e.get('item')!=r
      or sha(r['original_short'],r['original_long'])!=e['source_sha256']
      or candidate_sha(r)!=e['candidate_sha256'] or q['candidate_sha256']!=e['candidate_sha256']
      or q['source_sha256']!=e['source_sha256'] or not q['all_five_reports_current']
      or q['lint_errors'] or any(len(e.get(k,[]))!=3 or
          any(s.get('index')!=i or s.get('verdict')!='equivalent' for i,s in enumerate(e[k]))
          for k in ('first','second'))):
   raise ValueError('Comparison or QA differs')
  if any(x['package']==r['package'] for x in json.loads(EVIDENCE.read_text())):
   print('Already staged');return
  r=dict(r,language_checked=True)
  e['item']=r
  if not LOG.exists() or not any(json.loads(l).get('candidate_sha256')==e['candidate_sha256']
                                 for l in LOG.read_text().splitlines()):
   append(e)
  stage([(r,e)])
if __name__=='__main__':main()
