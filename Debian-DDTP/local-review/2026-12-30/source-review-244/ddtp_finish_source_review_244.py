import json,fcntl,time,textwrap
import ddtp_stage_source_review_244 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT,validate,structure_issues,triage
from ddtp_surface_language import issues
from ddtp_queue_correct_worker import candidate_sha
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']=='krecorder')
short,paras,note=s.REVIEW['krecorder']
row=draft(dict(raw,local_short=short,local_paragraphs=paras))
assert row
prefix=row['candidate_long'].rsplit('\n .\n',1)[0]
row['candidate_long']=prefix+'\n .\n'+'\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras[-1].splitlines())
validate(row)
assert not structure_issues(row['original_long'],row['candidate_long'])
assert not triage(row)['issues'],triage(row)['issues']
assert not issues(row),issues(row)
entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Källjämförelse med funktionslistans radindelning bevarad. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 stage([(row,entry)])
 append(entry)
