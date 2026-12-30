import fcntl,json,subprocess,tempfile,shutil,sys,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
root=Path.cwd();batch=root/'DDTP-archive-yeager-reviewed-715.json'
names={'transmission-common','scribus-data'}
with (root/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 rows=json.loads(batch.read_text())
 journal=[json.loads(l) for l in (root/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
 assert not any(r['package'] in names for r in journal)
 for r in rows:
  if r['package']=='transmission-common':
   r['candidate_long']=r['candidate_long'].replace('med grafiskt\n gränssnitt, kommandoradsgränssnitt','med grafiskt\n gränssnitt (GUI), kommandoradsgränssnitt (CLI)').replace('plattformsoberoende\n bakände','plattformsoberoende\n bakgrundssystem')
  if r['package']=='scribus-data':
   r['candidate_short']='Sidlayout med öppen källkod – datafiler'
   r['candidate_long']=r['candidate_long'].replace('professionella funktioner för sidlayout','professionella DTP-funktioner för sidlayout').replace('fyrfärgsseparationer','4-färgsseparationer').replace('Qt5 stöder','QT5 stöder')
  if r['package'] in names:
   r['candidate_long']='\n'.join('\n'.join(textwrap.wrap(l.strip(),width=78,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)) if len(l)>80 else l for l in r['candidate_long'].splitlines())
  validate(r)
 with tempfile.TemporaryDirectory() as tmp:
  stage=Path(tmp)/batch.name;write_json(stage,rows)
  subprocess.run([sys.executable,'ddtp_alla_granskningar.py',str(stage)],check=True)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
  with (root/'.ddtp-independent-evidence.lock').open('a') as elock:
   fcntl.flock(elock,fcntl.LOCK_EX)
   ep=root/'DDTP-separate-language-reviews.json';ev=json.loads(ep.read_text())
   for r in rows:
    if r['package'] in names:next(e for e in ev if e['package']==r['package'])['candidate_sha256']=candidate_sha(r)
   write_json(ep,ev)
   for p in [x for x in Path(tmp).iterdir() if x!=stage]+[stage]:shutil.copyfile(p,root/p.name)
