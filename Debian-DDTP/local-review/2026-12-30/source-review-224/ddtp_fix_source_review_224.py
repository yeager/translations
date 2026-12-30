import json,fcntl,time
import ddtp_stage_source_review_224 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT
from ddtp_queue_correct_worker import candidate_sha
from ddtp_package_flags import flag
old=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-610.json').read_text()) if r['package']=='infiniband-diags')
flag(old['package'],'manual_hold','Remove embedded soft hyphen before submission',old['source_sha256'],candidate_sha(old))
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']==old['package'])
short,paras,note=s.REVIEW[raw['package']]
paras=[p.replace(chr(173),'') for p in paras]
row=draft(dict(raw,local_short=short,local_paragraphs=paras))
assert row and chr(173) not in row['candidate_long']
entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Källjämförelse, med mjukt bindestreck borttaget. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 stage([(row,entry)])
 append(entry)
