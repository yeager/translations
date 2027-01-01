from pathlib import Path
import json,csv,copy
from collections import Counter
from fluent.syntax import FluentParser,FluentSerializer,ast
root=Path(__file__).resolve().parent
qa=root.parent/'luft-sv-review/qa'
cache=qa/'relocated-source-20270101'
snap={(r['file'],r['key']):r for rows in json.loads(Path('/tmp/luft-babblebird-live.json').read_text()).values() for r in rows}
p=FluentParser();s=FluentSerializer();files={}
def parse(t):
 out={}
 for n in p.parse(t).body:
  if isinstance(n,(ast.Message,ast.Term)):
   n.comment=None;out[('-' if isinstance(n,ast.Term) else '')+n.id.name]=s.serialize_entry(n).strip()
 return out
counts=Counter()
with (root/'delivery-differences.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['repository','file','key','status','state','stale','english','babblebird','main'])
 for r in csv.DictReader((qa/'relocated-audit-20270101/messages.tsv').open(),delimiter='\t'):
  status=r['translation']
  if status=='same':continue
  item=snap[r['original_file'],r['key']];tr=item['translation']
  path=cache/r['repository']/r['main_file'].replace('/en/','/sv/')
  if path not in files:files[path]=parse(path.read_text()) if path.exists() else {}
  w.writerow([r['repository'],r['main_file'].replace('/en/','/sv/'),r['key'],status,tr['state'] if tr else '',tr['stale'] if tr else '',item['body'],tr['body'] if tr else '',files[path].get(r['key'],'')])
  counts[status]+=1
print(dict(counts))
