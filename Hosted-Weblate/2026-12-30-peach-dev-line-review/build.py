from pathlib import Path
import json,re,collections,polib
d=Path(__file__).resolve().parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items(): yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
source=dict(flat(json.loads((d.parent/'peach-sv-review/original/dev/en.json').read_text())))
keys=list(source)
targets=json.loads((d/'targets.json').read_text())
fix={'dev':{keys[int(i)]:v for i,v in targets.items()}}
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items(): yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
def update(x,p,changes):
 if isinstance(x,dict):return {k:update(v,p+'.'+k,changes) for k,v in x.items()}
 return changes.get(p,x) if isinstance(x,str) else x
variables=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
po=polib.POFile()
po.metadata=polib.pofile(str(d.parent/'peach-semantic-review/catalog.po')).metadata
delta=[]; lines=[]
(d/'candidates').mkdir(exist_ok=True)
for c,changes in fix.items():
 en=dict(flat(json.loads((d.parent/f'peach-sv-review/original/{c}/en.json').read_text())))
 candidate=json.loads((d.parent/'peach-dev-flag-review/dev.sv.candidate.json').read_text())
 sv=dict(flat(candidate))
 for k,new in changes.items():
  assert k in en and k in sv,(c,k)
  assert collections.Counter(variables.findall(en[k]))==collections.Counter(variables.findall(new)),(c,k)
  assert collections.Counter(re.findall(r'(?<![\w-])--[a-z][a-z0-9-]*',en[k]))==collections.Counter(re.findall(r'(?<![\w-])--[a-z][a-z0-9-]*',new)),(c,k,'flags')
  assert collections.Counter(re.findall(r'`([^`]+)`',en[k]))==collections.Counter(re.findall(r'`([^`]+)`',new)),(c,k,'code')
  if sv[k]==new:continue
  delta.append(dict(component=c,key=k,source=en[k],before=sv[k],after=new))
  po.append(polib.POEntry(msgctxt=c+k,msgid=en[k],msgstr=new))
  lines.append(new)
 (d/f'candidates/{c}.sv.json').write_text(json.dumps(update(candidate,'',changes),ensure_ascii=False,indent=2)+'\n')
(d/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(lines)+'\n')
po.save(str(d/'catalog.po'))
print(len(delta),'rättningar')
