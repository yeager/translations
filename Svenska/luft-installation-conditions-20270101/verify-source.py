from pathlib import Path
import json,gzip,requests,time
from fluent.syntax import FluentParser,FluentSerializer,ast
r=Path(__file__).parent
rows=json.loads((r/'changes.json').read_text())
old={(x['area'],x['key']):x for x in json.load(gzip.open(r.parent/'luft-full-quality-20270101/catalog.json.gz','rt'))}
p=FluentParser();s=FluentSerializer()
def entries(text):
 out={}
 for n in p.parse(text).body:
  if isinstance(n,ast.Message):
   n.comment=None;out[n.id.name]=s.serialize_entry(n).strip()
 return out
cache={};result=[]
for c in rows:
 file=old[('meet-luft',c['key'])]['file'].replace('{lang}','en')
 if file not in cache:
  q=requests.get('https://raw.githubusercontent.com/Lantharos/Luft/3b5bf614a708499716cf291b80abb906af243d99/'+file,timeout=60);q.raise_for_status()
  cache[file]=entries(q.text);time.sleep(.3)
 expected=entries(c['key']+' '+c['source'])[c['key']]
 result.append({'key':c['key'],'file':file,'matches':cache[file].get(c['key'])==expected})
(r/'source-verification.json').write_text(json.dumps(result,indent=2)+'\n')
assert all(x['matches'] for x in result),result
print('Verified source',len(result))
