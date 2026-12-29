"""Compare public Babblebird values with the archived local Swedish review."""
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
from collections import Counter
import json,csv,sys,subprocess
root=Path(__file__).resolve().parent
checkout=Path(sys.argv[1]);snapshot=json.loads(Path(sys.argv[2]).read_text())
parser=FluentParser();serializer=FluentSerializer()
def normalize(n):
 if isinstance(n,ast.SelectExpression):
  exact=next((v for v in n.variants if isinstance(v.key,ast.NumberLiteral) and v.key.value=='1'),None)
  one=next((v for v in n.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one'),None)
  if exact and one and exact.value.equals(one.value):n.variants.remove(one)
 if isinstance(n,ast.BaseNode):
  for k,v in vars(n).items():
   if k!='span':normalize(v)
 elif isinstance(n,list):
  for v in n:normalize(v)
def canon(n):
 if not isinstance(n,(ast.Message,ast.Term)):return None
 n.comment=None;normalize(n)
 return serializer.serialize_entry(n).strip()
def catalog_text(text):
 return {('-' if isinstance(n,ast.Term) else '')+n.id.name:canon(n) for n in parser.parse(text).body if isinstance(n,(ast.Message,ast.Term))}
def catalog(path):
 return catalog_text(path.read_text()) if path.exists() else {}
def roof_catalog(path):
 result=subprocess.run(['git','-C','/tmp/luft-roof','show','origin/roof-pr-1:'+path],capture_output=True,text=True)
 return catalog_text(result.stdout) if result.returncode==0 else {}
def body(key,value):return canon(parser.parse_entry(key+' '+value))
manifest={v:k for k,v in json.loads((root/"supplements/manifest.json").read_text()).items()}
cache={};counts=Counter();areas={};diff=[]
for area,rows in snapshot.items():
 c=Counter()
 for row in rows:
  file,key=row['file'],row['key']
  if file not in cache:
   if file.startswith('locales/'):
    cache[file]=(roof_catalog(file.replace('{lang}','en')),roof_catalog(file.replace('{lang}','sv')))
   else:
    slug=manifest.get(file.replace('{lang}','en'))
    local=root/f'reviewed/supplements/{slug}/locales/sv/messages.ftl' if slug else checkout/file.replace('{lang}','sv')
    cache[file]=(catalog(checkout/file.replace('{lang}','en')),catalog(local))
  en,sv=cache[file]
  if key not in en or key not in sv:status='missing-in-pr'
  elif en[key]!=body(key,row['body']):status='source-differs'
  elif not row['translation']:status='missing-live'
  elif sv[key]==body(key,row['translation']['body']):status='match'
  else:status='translation-differs'
  c[status]+=1;counts[status]+=1
  if status!='match':diff.append([area,file,key,status,row['body'],row['translation']['body'] if row['translation'] else '',sv.get(key,'')])
 areas[area]=dict(c)
with (root/'qa/live-local-differences.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_ALL,lineterminator='\n')
 w.writerow(['area','file','key','status','english','live_swedish','local_swedish'])
 w.writerows([[ '\n'.join(line.rstrip() for line in v.split('\n')) for v in r] for r in diff])
summary={'counts':dict(counts),'areas':areas,'note':'Public snapshot compared with archived Luft review and linked Roof PR 1 (origin/roof-pr-1). Equivalent exact-one plural branches are normalized. Missing live entries may be present in the local archive.'}
(root/'qa/live-local-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(dict(counts)))
