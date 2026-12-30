from pathlib import Path
import json,re,collections,polib
d=Path(__file__).resolve().parent
rows=json.loads((d/'rows.json').read_text())
fix={}; seen=set()
for file in sorted(d.glob('targets-*.txt')):
 for line in file.read_text().splitlines():
  i,v=line.split('\t',1);i=int(i)
  assert i not in seen;seen.add(i)
  r=rows[i];v=v.replace('\\s',' ').replace('\\n','\n')
  fix.setdefault(r['component'],{})[r['key']]=v
(d/'fixes.json').write_text(json.dumps(fix,ensure_ascii=False,indent=2)+'\n')
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items(): yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
def update(x,p,changes):
 if isinstance(x,dict):return {k:update(v,p+'.'+k,changes) for k,v in x.items()}
 return changes.get(p,x) if isinstance(x,str) else x
variables=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
po=polib.POFile()
po.metadata=polib.pofile(str(d.parent/'peach-fetch-language-review/catalog.po')).metadata
delta=[]; lines=[]
(d/'candidates').mkdir(exist_ok=True)
for c,changes in fix.items():
 en=dict(flat(json.loads((d.parent/f'peach-sv-review/original/{c}/en.json').read_text())))
 candidate=json.loads((d.parent/f'peach-fetch-language-review/candidates/{c}.sv.json').read_text())
 sv=dict(flat(candidate))
 for k,new in changes.items():
  assert k in en and k in sv,(c,k)
  assert collections.Counter(variables.findall(en[k]))==collections.Counter(variables.findall(new)),(c,k)
  if sv[k]==new:continue
  delta.append(dict(component=c,key=k,source=en[k],before=sv[k],after=new))
  po.append(polib.POEntry(msgctxt=c+k,msgid=en[k],msgstr=new))
  lines.append(new)
 (d/f'candidates/{c}.sv.json').write_text(json.dumps(update(candidate,'',changes),ensure_ascii=False,indent=2)+'\n')
(d/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(lines)+'\n')
po.save(str(d/'catalog.po'))
print(len(delta),'rättningar')
