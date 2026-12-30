#!/usr/bin/env python3
"""Stage batch 107 only after live source and local QA checks."""
import json
import subprocess
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage

root=Path(__file__).resolve().parent
def run(*args):
 subprocess.run(args,cwd=root,check=True)
def main():
 rows=json.loads((root/'DDTP-ranked-curated-107.json').read_text())
 if not rows:return
 for r in rows:
  validate(r)
  if not (r.get('live_source_checked') and r.get('language_checked') and r.get('second_pass_checked') and r.get('review_note') and r.get('review_stage')=='yeager_local' and not triage(r)['issues']):
   raise ValueError('Review gate: '+r['package'])
 batch=root/'DDTP-archive-yeager-reviewed-558.json'
 if batch.exists():
  if json.loads(batch.read_text())!=rows:raise ValueError('Existing batch differs')
 else:write_json(batch,rows)
 run('/usr/bin/python3','ddtp_alla_granskningar.py',str(batch))
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 if report['all_five_reports_current']!=len(rows) or report['lint_errors']:raise ValueError('QA failed')
 run('systemctl','--user','start','--no-block','ddtp-archive-submit-worker.service')
if __name__=='__main__':main()
