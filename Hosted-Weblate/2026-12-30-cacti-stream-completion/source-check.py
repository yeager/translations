from pathlib import Path
import hashlib,json,subprocess
d=Path(__file__).resolve().parent
repo=Path('/tmp/cacti-stream-current-20261230')
files=[p for p in repo.rglob('*') if p.is_file() and p.suffix in ('.php','.js') and not any(x in p.parts for x in ('.git','locales','vendor','node_modules'))]
texts=[(p,p.read_text(errors='replace')) for p in files]
rows=[]
for n in ('000','100','200','275'):
 for r in json.loads((d/f'changes-{n}.json').read_text()):
  s=r['source'][0]
  variants={s,s.replace('\\','\\\\').replace("'","\\'"),json.dumps(s,ensure_ascii=False)[1:-1]}
  hits=[]
  for p,t in texts:
   for v in variants:
    pos=t.find(v)
    if pos>=0:
     hits.append(dict(file=str(p.relative_to(repo)),line=t.count('\n',0,pos)+1,sha256=hashlib.sha256(p.read_bytes()).hexdigest()));break
   if len(hits)>=3:break
  rows.append(dict(index=r['index'],source=s,matches=hits))
revision=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
(d/'source-evidence.json').write_text(json.dumps(dict(revision=revision,entries=rows),ensure_ascii=False,indent=2)+'\n')
print('Source matches',sum(bool(r['matches']) for r in rows),'of',len(rows))
print('Missing indices',[r['index'] for r in rows if not r['matches']][:30])
