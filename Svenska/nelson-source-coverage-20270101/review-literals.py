from pathlib import Path
import json,re
p=Path(__file__).parent
d=json.loads((p/'translations.json').read_text())
s=re.compile(r"'([A-Za-z][A-Za-z0-9_]{0,30})'")
t=re.compile(r'["“”]([^"“”\n]*)["“”]')
changes={};skipped=[]
for k,v in d.items():
 qs=s.findall(k)
 if not qs or all(q in v for q in qs):continue
 ts=t.findall(v)
 if len(qs)!=len(ts):
  skipped.append(k);continue
 it=iter(qs)
 w=t.sub(lambda m:"'"+next(it)+"'",v)
 changes[k]={'before':v,'after':w}
(p/'literal-candidates.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('aligned',len(changes),'unmatched',len(skipped))
for k,x in changes.items():print(k[:75].replace('\n',' '),'|',x['after'][:95].replace('\n',' '))
