from pathlib import Path
import json,re,collections,polib
d=Path(__file__).resolve().parent
base=d.parent/'peach-sv-review'
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
def update(x,p,changes):
 if isinstance(x,dict):return {k:update(v,p+'.'+k,changes) for k,v in x.items()}
 return changes.get(p,x) if isinstance(x,str) else x
en=dict(flat(json.loads((base/'original/dev/en.json').read_text())))
candidate=json.loads((d.parent/'peach-cli-language-review/candidates/dev.sv.json').read_text())
sv=dict(flat(candidate))
rows=[r for r in json.loads((d.parent/'peach-cli-language-review/flag-mismatches.json').read_text()) if r['component']=='dev']
targets={}
for file in sorted(d.glob('targets-*.txt')):
 for line in file.read_text().splitlines():
  i,t=line.split('\t',1);i=int(i)
  assert i not in targets
  targets[i]=t.replace('\\s',' ').replace('\\n','\n')
assert set(targets)==set(range(len(rows)))
flags=re.compile(r'(?<![\w-])--[a-z][a-z0-9-]*\b')
variables=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
delta=[];changes={}
po=polib.POFile();po.metadata=polib.pofile(str(d.parent/'cacti-weathermap-history/review.po')).metadata
for i,r in enumerate(rows):
 k=r['key'];s=en[k];t=targets[i]
 assert collections.Counter(flags.findall(s))==collections.Counter(flags.findall(t)),(i,'flags')
 assert collections.Counter(variables.findall(s))==collections.Counter(variables.findall(t)),(i,'variables')
 assert re.match(r'^\s*',s)[0]==re.match(r'^\s*',t)[0] and re.search(r'\s*$',s)[0]==re.search(r'\s*$',t)[0],(i,'boundary')
 changes[k]=t
 delta.append(dict(key=k,source=s,before=sv[k],after=t))
 po.append(polib.POEntry(msgctxt=k,msgid=s,msgstr=t))
(d/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(d/'dev.sv.candidate.json').write_text(json.dumps(update(candidate,'',changes),ensure_ascii=False,indent=2)+'\n')
po.save(str(d/'catalog.po'));(d/'text.txt').write_text('\n'.join(r['after'] for r in delta)+'\n')
print('Reviewed',len(delta),'all flags and variables preserved')
