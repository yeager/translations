#!/usr/bin/env python3
"""Bind a newly active Tcl/Tk revision to its previously saved source."""
import json
import os
import tempfile
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_revision_selection import already_done
from ddtp_submission_readiness import ready
from ddtp_account_language_pass import load_passes

ROOT=Path(__file__).resolve().parent

def main():
 rows=json.loads((ROOT/'DDTP-archive-yeager-reviewed-556.json').read_text())
 row=next(r for r in rows if r['package']=='tk-table')
 journal=[json.loads(l) for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines() if l.strip()]
 old=[r for r in journal if r['package']=='tk-table'][-1]
 assert old['status']=='saved_verified' and old['description_id']==127442
 assert row['description_id']==335265 and old['source_sha256']!=row['source_sha256']
 assert ready(row,load_passes())
 path=ROOT/'DDTP-archive-replacements.json'
 manifest=json.loads(path.read_text())
 entry=dict(kind='changed_source_new_description',
  old_description_id=old['description_id'],new_description_id=row['description_id'],
  old_source_sha256=old['source_sha256'],old_candidate_sha256=old['candidate_sha256'],
  source_sha256=row['source_sha256'],new_candidate_sha256=candidate_sha(row),
  note='Forky now serves a distinct Tcl/Tk description. Exact live ID and source verified; new translation reviewed in batch 556.')
 if 'tk-table' in manifest and manifest['tk-table']!=entry:
  raise ValueError('Existing replacement differs')
 assert not already_done(row,{'tk-table':old},{'tk-table':entry})
 manifest['tk-table']=entry
 with tempfile.NamedTemporaryFile(mode='w',dir=ROOT,delete=False) as f:
  json.dump(manifest,f,ensure_ascii=False,indent=2); f.write('\n'); tmp=f.name
 os.replace(tmp,path)
 print('Recorded exact tk-table revision replacement')
if __name__=='__main__':main()
