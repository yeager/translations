import json,fcntl,time
import ddtp_stage_source_review_268 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT,validate,structure_issues,triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_package_flags import flag
name='android-file-transfer'
old=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-695.json').read_text()) if r['package']==name)
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']==name)
short,paras,note=s.REVIEW[name]
row=draft(dict(raw,local_short=short,local_paragraphs=paras))
assert row
import textwrap
row['candidate_long']='\n'.join(' '+line for para in paras[0].splitlines() for line in textwrap.wrap(para.strip(),width=73,initial_indent=('   ' if para.startswith('  ') else ''),subsequent_indent='   ' if para.startswith('  ') else ''))
validate(row)
assert not structure_issues(row['original_long'],row['candidate_long'])
assert not triage(row)['issues'] and not issues(row)
entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Bevarad numrerad funktionslista. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 flag(name,'manual_hold','Preserve numbered list layout',old['source_sha256'],candidate_sha(old))
 stage([(row,entry)])
 append(entry)
