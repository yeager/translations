#!/usr/bin/env python3
"""Scan signed QA inventory for missing literal tool names."""
import argparse
import hashlib
import json
from pathlib import Path
from ddtp_structure_gate import literal_tool_list_issues
from ddtp_queue_correct_worker import candidate_sha

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('inventory',type=Path)
 ap.add_argument('output',type=Path)
 args=ap.parse_args()
 files=sorted(args.inventory.glob('DDTP-signed-qa-inventory-[0-9][0-9][0-9].json'))
 if not files: raise ValueError('No signed QA inventory batches')
 findings=[]; count=0; hashes={}
 for path in files:
  raw=path.read_bytes()
  hashes[path.name]=hashlib.sha256(raw).hexdigest()
  for row in json.loads(raw):
   count+=1
   issues=literal_tool_list_issues(row['original_long'],row['candidate_long'])
   if issues:
    findings.append(dict(package=row['package'],source_sha256=row['source_sha256'],
                         candidate_sha256=candidate_sha(row),issues=issues))
 out=dict(inventory=args.inventory.name,batch_sha256=hashes,checked=count,
          findings=findings,advisory_only=True)
 args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Checked',count,'findings',len(findings))
if __name__=='__main__':main()
