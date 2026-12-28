"""Compare public live rows with the locally reviewed catalogs. No writes to Babblebird."""
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
from collections import Counter
import json,csv
r=Path(__file__).resolve().parent;p=FluentParser();ser=FluentSerializer()
def entries(s):
 return {('-' if isinstance(x,ast.Term) else '')+x.id.name:x for x in p.parse(s).body if isinstance(x,(ast.Message,ast.Term))}
def norm(x):
 import copy
 x=copy.deepcopy(x);x.comment=None
 return ser.serialize_entry(x).strip()
local={}
manifest=json.loads((r/'supplements/manifest.json').read_text())
for slug,path in manifest.items():
 en=entries((r/f'original/supplements/{slug}/locales/en/messages.ftl').read_text())
 sv=entries((r/f'reviewed/supplements/{slug}/locales/sv/messages.ftl').read_text())
 local[path.replace('/en/','/{lang}/')]=(en,sv)
roof=r/'linked-roof'
for f in (roof/'source/en').glob('*.ftl'):
 local['locales/{lang}/'+f.name]=(entries(f.read_text()),entries((roof/'reviewed/sv'/f.name).read_text()))
snap=json.loads(Path('/tmp/luft-babblebird-live.json').read_text());report=[];details=[];pairs=[]
for area,rows in snap.items():
 counts=Counter()
 for row in rows:
  path,k=row['file'],row['key'];trans=row['translation'];pair=local.get(path)
  if not pair or k not in pair[0] or k not in pair[1]:
   counts['missing_without_local' if not trans else 'existing_without_local']+=1;continue
  en,sv=pair
  live_en=entries(k+' '+row['body']).get(k)
  if not live_en or norm(live_en)!=norm(en[k]):
   counts['source_mismatch']+=1;continue
  target=norm(sv[k])
  live_sv=entries(k+' '+trans['body']).get(k) if trans else None
  state='missing_with_local' if not trans else 'same' if live_sv and norm(live_sv)==target else 'different'
  counts[state]+=1
  if state in ['missing_with_local','different']:details.append([area,path,k,state])
  if state=='different':
   pairs.append([area,path,k,norm(en[k]),norm(live_sv) if live_sv else trans['body'],target])
 report.append({'area':area,**counts})
out=r/'qa/babblebird';out.mkdir(parents=True,exist_ok=True)
(out/'local-comparison.json').write_text(json.dumps(report,indent=2)+'\n')
with (out/'local-differences.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['area','file','key','status']);w.writerows(details)
with (out/'live-local-differences.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['area','file','key','english','live','local']);w.writerows(pairs)
print(dict(sum((Counter({k:v for k,v in x.items() if k!='area'}) for x in report),Counter())))
