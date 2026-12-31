import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 e=next(r for r in reversed(json.loads(s.EVIDENCE.read_text())) if r['package']=='libclass-unload-perl')
 old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']==e['package'])
 assert candidate_sha(old)==e['candidate_sha256']
 row=dict(old,candidate_short='Perlmodul för att läsa ur en klass vid körning')
 assert candidate_sha(row)!=candidate_sha(old)
 flag(old['package'],'manual_hold','Corrected unloading terminology',old['source_sha256'],candidate_sha(old))
 s.stage([(row,dict(manual_note='Corrected the short description to describe unloading a class.',compared_at=time.time()))])
