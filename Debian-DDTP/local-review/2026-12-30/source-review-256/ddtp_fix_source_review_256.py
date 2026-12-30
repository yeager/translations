import json,fcntl,time,textwrap
import ddtp_stage_source_review_256 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT,validate,structure_issues,triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_package_flags import flag
name='libhpdf-2.3.0'
old=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-672.json').read_text()) if r['package']==name)
raw=next(r for r in json.loads(s.SOURCE.read_text()) if r['package']==name)
short,paras,note=s.REVIEW[name]
paras=[p.replace('Dispositioner samt text- och länkhänvisningar','Dokumentöversikter samt text- och län annoteringar'.replace('län annoteringar','länkannoteringar')).replace('text- och länkannoteringar','text- och länkannoteringar') for p in paras]
row=draft(dict(raw,local_short=short,local_paragraphs=paras))
assert row
lines=paras[0].splitlines()
row['candidate_long']='\n'.join(textwrap.fill(p.strip(),79,initial_indent=' ' if i==0 else '  ',subsequent_indent=' ' if i==0 else '     ',break_long_words=False,break_on_hyphens=False) for i,p in enumerate(lines))
validate(row)
assert not structure_issues(row['original_long'],row['candidate_long'])
assert not triage(row)['issues'] and not issues(row)
entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Bevarad numrerad lista och förtydligade PDF-annoteringar. '+note,compared_at=time.time(),timestamp=time.time())
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 flag(name,'manual_hold','Preserve numbered feature list and annotation terminology',old['source_sha256'],candidate_sha(old))
 stage([(row,entry)])
 append(entry)
