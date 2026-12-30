#!/usr/bin/env python3
"""Correct the Swedish term for the unreserved character set."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_package_flags import flag

with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 old=next(r for r in json.loads(Path('DDTP-archive-yeager-reviewed-950.json').read_text()) if r['package']=='liburl-encode-perl')
 flag(old['package'],'manual_hold','Incorrect Swedish rendering of unreserved character set',old['source_sha256'],candidate_sha(old))
 row=dict(old,candidate_long=old['candidate_long'].replace('oavgränsade','oreserverade'))
 assert row['candidate_long']!=old['candidate_long']
 from ddtp_send_parallel import validate
 validate(row)
 entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Corrected unreserved character set to oreserverade tecken.',compared_at=time.time(),timestamp=time.time())
 s.stage([(row,entry)])
 s.append(entry)
