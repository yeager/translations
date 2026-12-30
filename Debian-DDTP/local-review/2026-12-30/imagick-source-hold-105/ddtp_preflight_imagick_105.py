#!/usr/bin/env python3
"""Record a read-only active-source check for the signed Imagick correction."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import verify_description, DescriptionUnavailable
ROOT=Path(__file__).resolve().parent

def main():
 batch=ROOT/'DDTP-signed-qa-fixes-015.json'
 raw=batch.read_bytes()
 row=next(r for r in json.loads(raw) if r['package']=='php8.6-imagick')
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(raw).hexdigest()
 qa=next(r for r in report['rows'] if r['package']==row['package'])
 assert qa['all_five_reports_current'] and not qa['lint_errors']
 assert qa['candidate_sha256']==candidate_sha(row) and qa['source_sha256']==row['source_sha256']
 result=dict(package=row['package'],source_sha256=row['source_sha256'],
  previous_sha256=row['signed_previous_sha256'],proposed_sha256=candidate_sha(row),
  batch_sha256=hashlib.sha256(raw).hexdigest(),checked_at=time.time(),read_only=True)
 try:
  desc,published=verify_description(dict(row,description_id=None),delay=10,with_publication=True)
  result.update(state='active_source_available',description_id=desc,published=published)
 except DescriptionUnavailable:
  result.update(state='source_unavailable',assessment='No active Forky description ID matched the signed English at check time.')
 out=ROOT/'DDTP-imagick-preflight-105.json'
 if out.exists():raise FileExistsError(out)
 out.write_text(json.dumps(result,indent=2)+'\n')
 print(result['state'])
if __name__=='__main__':main()
