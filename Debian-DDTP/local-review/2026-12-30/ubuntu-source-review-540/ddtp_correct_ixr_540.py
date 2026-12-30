"""Remove a duplicated phrase in the local IXR translation."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_source_comparisons_446 import wrap
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 e=next(r for r in json.loads(s.EVIDENCE.read_text()) if r['package']=='php-kissifrot-php-ixr')
 old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']==e['package'])
 assert candidate_sha(old)==e['candidate_sha256']
 row=dict(old)
 row['candidate_long']='\n .\n'.join(wrap(' '.join(p.split()).replace('XML-RPC:s funktion som möjligt','XML-RPC:s funktion')) for p in old['candidate_long'].split('\n .\n'))
 assert candidate_sha(row)!=candidate_sha(old)
 flag(old['package'],'manual_hold','Removed duplicated wording',old['source_sha256'],candidate_sha(old))
 s.stage([(row,dict(manual_note='Removed duplicated phrase after source comparison.',compared_at=time.time()))])
