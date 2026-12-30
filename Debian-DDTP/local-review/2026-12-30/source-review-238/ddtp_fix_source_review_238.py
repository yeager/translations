import json,fcntl,time
import ddtp_stage_source_review_238 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT
from ddtp_queue_correct_worker import candidate_sha
from ddtp_package_flags import flag

jobs=[]
old_rows=json.loads((ROOT/'DDTP-archive-yeager-reviewed-635.json').read_text())
sources=json.loads(s.SOURCE.read_text())
for name in ('libastrometry0t64','remctl-server'):
 old=next(r for r in old_rows if r['package']==name)
 raw=next(r for r in sources if r['package']==name)
 short,paras,note=s.REVIEW[name]
 row=draft(dict(raw,local_short=short,local_paragraphs=paras))
 assert row
 flag(name,'manual_hold','Remove invisible or mixed-script character before submission',old['source_sha256'],candidate_sha(old))
 entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Källjämförelse med tecken korrigerade. '+note,compared_at=time.time(),timestamp=time.time())
 jobs.append((row,entry))
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 stage(jobs)
 for _,entry in jobs:append(entry)
