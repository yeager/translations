import json,re
from pathlib import Path
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(k,))
 elif isinstance(x,list):
  for i,v in enumerate(x):yield from flat(v,p+(i,))
 else:yield p,x
def put(x,k,v):
 for a in k[:-1]:x=x[a]
 x[k[-1]]=v
en=json.loads(Path('en.json').read_text());sv=json.loads(Path('sv.json').read_text())
a=dict(flat(en));b=dict(flat(sv))
same=[(k,v) for k,v in a.items() if isinstance(v,str) and v==b.get(k) and len(v)>35]
Path('untranslated.json').write_text(json.dumps([{'index':i,'key':list(k),'source':v} for i,(k,v) in enumerate(same)],ensure_ascii=False,indent=2)+'\n')
changes=[]
for line in Path('targets.tsv').read_text().splitlines() if Path('targets.tsv').exists() else []:
 i,t=line.split('\t',1);k,source=same[int(i)]
 assert sorted(re.findall(r'{{[^{}]+}}|\$\{[^{}]+\}|%\w|<[^>]+>',source))==sorted(re.findall(r'{{[^{}]+}}|\$\{[^{}]+\}|%\w|<[^>]+>',t)),(i,source,t)
 put(sv,k,t);changes.append({'key':list(k),'source':source,'target':t})
short=json.loads(Path('short-identical.json').read_text())
for line in Path('short-targets.tsv').read_text().splitlines():
 i,t=line.split('\t',1);r=short[int(i)];k=tuple(r['key']);source=r['source']
 assert b[k]==source
 assert sorted(re.findall(r'{{[^{}]+}}|\$\{[^{}]+\}|%\w|<[^>]+>',source))==sorted(re.findall(r'{{[^{}]+}}|\$\{[^{}]+\}|%\w|<[^>]+>',t)),(i,source,t)
 put(sv,k,t);changes.append({'key':list(k),'source':source,'target':t})
Path('sv-reviewed.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
Path('changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Long identical',len(same),'corrected',len(changes))
