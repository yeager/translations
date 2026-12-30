import json,fcntl,time
import ddtp_stage_source_review_269 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT,validate,structure_issues,triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_package_flags import flag
name='bootlogd'
old=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-697.json').read_text()) if r['package']==name)
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']==name)
short,paras,note=s.REVIEW[name]
row=draft(dict(raw,local_short=short,local_paragraphs=paras))
assert row and not triage(row)['issues'] and not issues(row)
entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Korrigerad benämning på systemd som standard-init-system. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 flag(name,'manual_hold','Correct default init system terminology',old['source_sha256'],candidate_sha(old))
 stage([(row,entry)])
 append(entry)
