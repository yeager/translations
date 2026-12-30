#!/usr/bin/env python3
"""Correct the PKCS #11 interface wording before submission."""
import json, fcntl, time
import ddtp_stage_source_review_298 as s
from ddtp_workbench_semantic_stage import draft, stage, append, ROOT, triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_package_flags import flag
name='libsofthsm2'
old=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-833.json').read_text()) if r['package']==name)
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']==name)
short,paras,note=s.REVIEW[name]
row=draft(dict(raw,local_short='Kryptografiskt lager med åtkomst via PKCS #11',local_paragraphs=paras))
assert row and not triage(row)['issues'] and not issues(row)
entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Corrected PKCS #11 interface wording. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 flag(name,'manual_hold','Superseded by corrected PKCS #11 wording',old['source_sha256'],candidate_sha(old))
 stage([(row,entry)])
 append(entry)
