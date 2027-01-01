import json,re,copy
from pathlib import Path
p=Path(__file__).parent
read=lambda f:json.loads((p/f).read_text())
def flat(o,prefix=()):
 if isinstance(o,dict):
  for k,v in o.items():yield from flat(v,prefix+(k,))
 else:yield prefix,o
src=dict(flat(read('source-en.json')));base=read('base-sv.json');original=dict(flat(base))
assert src.keys()==original.keys()
result=copy.deepcopy(base);seen=set()
for r in read('ledger.json'):
 k=tuple(r['key'].split('.'))
 assert k not in seen and src[k]==r['source'] and original[k]==r['before']
 assert sorted(re.findall(r'{{.*?}}',src[k]))==sorted(re.findall(r'{{.*?}}',r['after']))
 seen.add(k);node=result
 for part in k[:-1]:node=node[part]
 node[k[-1]]=r['after']
assert result==read('sv-common.json')
print('Verifierade',len(src),'nycklar och',len(seen),'ändringar')
