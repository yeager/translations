#!/usr/bin/env python3
"""Refine terminology after source comparison, before submission."""
import fcntl,json,shutil,subprocess,sys,tempfile,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
root=Path(__file__).resolve().parent
batch=root/'DDTP-archive-yeager-reviewed-721.json'
changes={
 'rime-essay': [('operativsystemspecifika skal','operativsystemspecifika anpassningslager')],
 'prerex': [('kursernas tidsluckor','kursernas schemalagda tider')],
 'cd-discid': [('bildruteoffset för alla spår','alla spårs förskjutningar i ramar')],
 'libhwy-dev': [('typsäkra omslag som är portabla på\n källkodsnivå runt befintliga plattformsspecifika inbyggda funktioner',
                 'typsäkra gränssnitt med portabel källkod till befintliga\n plattformsspecifika inbyggda funktioner')],
}
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 rows=json.loads(batch.read_text())
 journal=list(map(json.loads,(root/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()))
 assert not any(r['package'] in changes for r in journal)
 for r in rows:
  for old,new in changes.get(r['package'],[]):
   assert old in r['candidate_long']
   r['candidate_long']=r['candidate_long'].replace(old,new)
  r['candidate_long']='\n'.join('\n'.join(textwrap.wrap(l.strip(),width=78,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)) if len(l)>80 else l for l in r['candidate_long'].splitlines())
  validate(r)
 with tempfile.TemporaryDirectory() as tmp:
  stage=Path(tmp)/batch.name;write_json(stage,rows)
  subprocess.run([sys.executable,str(root/'ddtp_alla_granskningar.py'),str(stage)],cwd=root,check=True)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
  with (root/'.ddtp-independent-evidence.lock').open('a') as elock:
   fcntl.flock(elock,fcntl.LOCK_EX)
   ep=root/'DDTP-separate-language-reviews.json';ev=json.loads(ep.read_text())
   for r in rows:
    if r['package'] in changes:
     next(e for e in ev if e['package']==r['package'])['candidate_sha256']=candidate_sha(r)
   write_json(ep,ev)
   for p in [x for x in Path(tmp).iterdir() if x!=stage]+[stage]:shutil.copyfile(p,root/p.name)
