#!/usr/bin/env python3
"""Check live description IDs for a signed correction batch without writing to DDTP."""
import argparse,fcntl,json,re,time
from pathlib import Path
from ddtp_check_signed_live_availability import inspect,OUTPUT
from ddtp_queue_correct_worker import candidate_sha
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--batch',required=True)
 args=ap.parse_args()
 if not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json',args.batch):
  ap.error('Invalid batch')
 rows=json.loads((ROOT/args.batch).read_text())
 for r in rows:
  time.sleep(10)
  ids=inspect(r['package'])
  record=dict(package=r['package'],source_sha256=r['source_sha256'],
   signed_previous_sha256=r['signed_previous_sha256'],candidate_sha256=candidate_sha(r),
   release_sha256=r['release_sha256'],description_ids=ids,
   state='no_live_description_ids' if not ids else 'requires_source_check',
   checked_at=time.time(),read_only=True)
  with (ROOT/'.ddtp-signed-availability.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   existing=json.loads(OUTPUT.read_text()) if OUTPUT.exists() else []
   existing=[x for x in existing if x['package']!=r['package']]
   write_json(OUTPUT,existing+[record])
  print(r['package'],record['state'],flush=True)
if __name__=='__main__':main()
