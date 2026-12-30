import json,fcntl,time,textwrap
import ddtp_stage_source_review_241 as s
from ddtp_workbench_semantic_stage import draft,stage,append,ROOT,validate,structure_issues,triage
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_package_flags import flag

old_rows=json.loads((ROOT/'DDTP-archive-yeager-reviewed-642.json').read_text())
sources=json.loads(s.SOURCE.read_text())
jobs=[]
for name in ('libnanomsg5','linux-headers-7.3.9+deb14-amd64'):
 old=next(r for r in old_rows if r['package']==name)
 raw=next(r for r in sources if r['package']==name)
 short,paras,note=s.REVIEW[name]
 if name.startswith('linux-'):
  paras=[p.replace('kärnhuvudfilerna','kärnans headerfiler') for p in paras]
 row=draft(dict(raw,local_short=short,local_paragraphs=paras))
 assert row
 if name=='libnanomsg5':
  prefix=row['candidate_long'].rsplit('\n .\n',1)[0]
  lines=paras[-1].splitlines()
  row['candidate_long']=prefix+'\n .\n'+'\n'.join(textwrap.fill(x,79,initial_indent='   ',subsequent_indent='            ',break_long_words=False,break_on_hyphens=False) for x in lines)
 validate(row)
 assert not structure_issues(row['original_long'],row['candidate_long'])
 assert not triage(row)['issues'],triage(row)['issues']
 assert not issues(row),issues(row)
 jobs.append((old,row,note))
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 for old,row,note in jobs:
  flag(old['package'],'manual_hold','Preserve list layout or correct header terminology',old['source_sha256'],candidate_sha(old))
 entries=[(row,dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Källjämförelse med korrigerad formatering och terminologi. '+note,compared_at=time.time(),timestamp=time.time())) for _,row,note in jobs]
 stage(entries)
 for _,entry in entries:append(entry)
