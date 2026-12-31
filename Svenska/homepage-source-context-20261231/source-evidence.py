from pathlib import Path
import json,subprocess
r=Path(__file__).resolve().parent
repo=Path('/home/yeager/.cache/homepage-source-review-20261231')
rev=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
changes=json.loads((r/'changes.json').read_text())
files=list((repo/'src').rglob('*.jsx'))
texts={p:p.read_text(errors='replace').splitlines() for p in files if not p.name.endswith('.test.jsx')}
out={}
for c in changes:
 key=c['key'];widget,leaf=key.split('.',1);hits=[]
 for p,lines in texts.items():
  if f'/{widget}/' not in str(p) and widget not in ('widget','stocks'):continue
  for i,line in enumerate(lines,1):
   if key in line:hits.append({'path':str(p.relative_to(repo)),'line':i})
 out[key]=hits[:12]
(r/'source-evidence.json').write_text(json.dumps({'revision':rev,'references':out},indent=2)+'\n')
print('Direkta kodreferenser',sum(bool(v) for v in out.values()),'av',len(out))
