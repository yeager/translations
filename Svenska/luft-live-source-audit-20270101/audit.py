import subprocess,json,time,gzip,collections,concurrent.futures,urllib.parse
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
p=Path(__file__).parent
def get(url):
 return subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url])
def js(url):return json.loads(get(url))
base='https://babblebird.dev/api/projects/lantharos/luft'
areas=js(base+'/areas?lang=sv')
rows=[]
for a in areas:
 root=base+'/areas/'+a['slug']+'/strings?lang=sv&filter=all';url=root
 while url:
  d=js(url)
  rows.extend({'area':a['slug'],**{k:r[k] for k in ('key','file','body','translation')}} for r in d['rows'])
  url=root+'&after='+urllib.parse.quote(str(d['next'])) if d['next'] else None
  time.sleep(.25)
for r in rows:
 if r.get('translation'):r['translation']={k:r['translation'].get(k) for k in ('body','state','stale','flags')}
with gzip.open(p/'babblebird.json.gz','wt') as f:json.dump(rows,f,ensure_ascii=False)
heads={n:json.loads(get('https://api.github.com/repos/Lantharos/'+n+'/commits/main'))['sha'] for n in ('Luft','Roof')}
parser=FluentParser();ser=FluentSerializer()
def entries(s):
 result={}
 for n in parser.parse(s).body:
  if isinstance(n,(ast.Message,ast.Term)):
   n.comment=None
   result[('-' if isinstance(n,ast.Term) else '')+n.id.name]=ser.serialize_entry(n).strip()
 return result
def canon(k,s):return entries(k+' '+s).get(k) if s else None
files={(('Roof' if r['file'].startswith('locales/') else 'Luft'),r['file'].replace('{lang}',lang)) for r in rows for lang in ('en','sv')}
def fetch(x):
 repo,path=x
 url='https://raw.githubusercontent.com/Lantharos/'+repo+'/'+heads[repo]+'/'+urllib.parse.quote(path)
 try:return x,entries(get(url).decode())
 except subprocess.CalledProcessError as e:return x,None
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: catalogs=dict(pool.map(fetch,sorted(files)))
diff=[];counts=collections.Counter()
for r in rows:
 repo='Roof' if r['file'].startswith('locales/') else 'Luft'
 en=catalogs[repo,r['file'].replace('{lang}','en')];sv=catalogs[repo,r['file'].replace('{lang}','sv')]
 k=r['key'];t=r['translation'] or {}
 ss='same' if en and en.get(k)==canon(k,r['body']) else 'missing' if not en or k not in en else 'different'
 ts='file_missing' if sv is None else 'key_missing' if k not in sv else 'same' if sv[k]==canon(k,t.get('body')) else 'different'
 counts[repo,ss,ts]+=1
 if ss!='same' or ts!='same':
  diff.append({**r,'repo':repo,'source_status':ss,'target_status':ts,'main_source':(en or {}).get(k),'main_target':(sv or {}).get(k)})
with gzip.open(p/'differences.json.gz','wt') as f:json.dump(diff,f,ensure_ascii=False)
summary={'heads':heads,'rows':len(rows),'files':len(files),'counts':[{'repo':a,'source':b,'target':c,'count':v} for (a,b,c),v in sorted(counts.items())]}
(p/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False),flush=True)
