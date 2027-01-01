from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import json,csv,subprocess,urllib.request,urllib.error,time,copy,gzip
from fluent.syntax import FluentParser,FluentSerializer,ast
root=Path(__file__).resolve().parent
cache=root.parent/'.luft-pr-delivery-cache-20270101';cache.mkdir(exist_ok=True)
repos={'Luft':('Lantharos/Luft',26),'Roof':('Lantharos/Roof',2)}
p=FluentParser();s=FluentSerializer()
def norm(n):
 n=copy.deepcopy(n);n.comment=None
 def walk(x):
  if isinstance(x,ast.SelectExpression):
   a=next((v for v in x.variants if isinstance(v.key,ast.NumberLiteral) and v.key.value=='1'),None)
   b=next((v for v in x.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one'),None)
   if a and b and a.value.equals(b.value):x.variants.remove(b)
  if isinstance(x,ast.BaseNode):
   for k,v in vars(x).items():
    if k!='span':walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(n);return s.serialize_entry(n).strip()
def parse(t):
 return {('-' if isinstance(n,ast.Term) else '')+n.id.name:norm(n) for n in p.parse(t).body if isinstance(n,(ast.Message,ast.Term))}
heads={}
for name,(repo,pr) in repos.items():
 heads[name]=subprocess.check_output(['gh','pr','view',str(pr),'-R',repo,'--json','headRefOid','--jq','.headRefOid'],text=True).strip()
mapping=list(csv.DictReader((root/'mapping.tsv').open(),delimiter='\t'))
snap={(r['file'],r['key']):r for rows in json.load(gzip.open(root/'snapshot.json.gz','rt',encoding='utf-8')).values() for r in rows}
assert all((r['original_file'],r['key']) in snap for r in mapping)
paths={(r['repository'],r['main_file'].replace('/en/','/'+lang+'/')) for r in mapping for lang in ('en','sv') if r['main_file']}
def fetch(item):
 name,path=item;repo=repos[name][0];dst=cache/name/heads[name]/path;dst.parent.mkdir(parents=True,exist_ok=True)
 if dst.exists():return item,parse(dst.read_text())
 url=f'https://raw.githubusercontent.com/{repo}/{heads[name]}/{path}'
 for i in range(4):
  try:
   with urllib.request.urlopen(url,timeout=25) as f:data=f.read().decode()
   dst.write_text(data);return item,parse(data)
  except urllib.error.HTTPError as e:
   if e.code==404:return item,{}
   if i==3:raise
  except OSError:
   if i==3:raise
  time.sleep(2**i)
with ThreadPoolExecutor(max_workers=5) as pool:files=dict(pool.map(fetch,paths))
counts=Counter()
with (root/'differences.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['repository','area','file','key','status','source','pr_source','live','pr'])
 for r in mapping:
  name=r['repository'];k=r['key'];path=r['main_file'];item=snap[r['original_file'],k]
  en=files.get((name,path),{}).get(k)
  sv=files.get((name,path.replace('/en/','/sv/')),{}).get(k)
  source=parse(k+' '+item['body']).get(k)
  tr=item['translation'];target=parse(k+' '+tr['body']).get(k) if tr else None
  status='missing-pr-source' if not en else 'source-differs' if en!=source else 'missing-live' if not tr else 'missing-pr' if not sv else 'match' if sv==target else 'different'
  counts[name,status]+=1
  if status!='match':w.writerow([name,r['area'],path,k,status,item['body'],en or '',tr['body'] if tr else '',sv or ''])
for name,(repo,pr) in repos.items():
 now=subprocess.check_output(['gh','pr','view',str(pr),'-R',repo,'--json','headRefOid','--jq','.headRefOid'],text=True).strip()
 assert now==heads[name],f'{name} PR changed during audit'
summary={'heads':heads,'counts':[{'repository':n,'status':st,'count':v} for (n,st),v in sorted(counts.items())]}
(root/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
