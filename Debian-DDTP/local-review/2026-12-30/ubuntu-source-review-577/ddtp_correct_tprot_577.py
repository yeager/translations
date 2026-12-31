"""Correct wording in the t-prot Swedish description."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_source_comparisons_446 import wrap
root=Path(__file__).resolve().parent
with (root/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 e=next(r for r in reversed(json.loads(s.EVIDENCE.read_text())) if r['package']=='t-prot')
 old=next(r for r in json.loads((root/e['batch']).read_text()) if r['package']==e['package'])
 assert candidate_sha(old)==e['candidate_sha256']
 row=dict(old,candidate_long=old['candidate_long'].replace('svarsstril','svarsstil').replace('sändlistefötter','sidfötter från sändlistor'))
 row['candidate_long']='\n .\n'.join(wrap(' '.join(p.split())) for p in row['candidate_long'].split('\n .\n'))
 assert candidate_sha(row)!=candidate_sha(old)
 flag(old['package'],'manual_hold','Corrected Swedish wording',old['source_sha256'],candidate_sha(old))
 s.stage([(row,dict(manual_note='Corrected Swedish spelling and mailing-list terminology.',compared_at=time.time()))])
