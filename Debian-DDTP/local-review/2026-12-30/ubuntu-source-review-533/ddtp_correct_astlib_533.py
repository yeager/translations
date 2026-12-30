"""Refine the Swedish astronomical coordinate-system terminology."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_source_comparisons_446 import wrap
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 e=next(r for r in json.loads(s.EVIDENCE.read_text()) if r['package']=='python3-astlib')
 old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']=='python3-astlib')
 assert candidate_sha(old)==e['candidate_sha256']
 row=dict(old)
 row['candidate_long']=wrap(' '.join(old['candidate_long'].split()).replace('världens koordinatsystem','världskoordinatsystemet'))
 flag(old['package'],'manual_hold','Refine WCS terminology',old['source_sha256'],candidate_sha(old))
 s.stage([(row,dict(manual_note='Refined Swedish WCS terminology against source.',compared_at=time.time()))])
