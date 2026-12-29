import requests,time,pathlib,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token();o=pathlib.Path(__file__).parent/'peach-catalog-full-550';res=[]
def req(m,u,**kw):
 for _ in range(5):
  r=s.request(m,u,timeout=90,**kw)
  if r.status_code==429:
   t=int(r.headers.get('Retry-After','60'))
   if t>180:raise RuntimeError('Rate limited')
   time.sleep(t+2);continue
  r.raise_for_status();time.sleep(3);return r.json()
 raise RuntimeError('Rate limited')
for source,ctx,old,new in [('{{cup}} cup','entityFacts.cup',['{{cup}}-kupa'],['Kupstorlek {{cup}}']),('Co-stars','entityHero.costars',['Medverkande kollegor'],['Medspelare'])]:
 u='https://hosted.weblate.org/api/translations/peach/catalog/sv/units/'
 j=req('GET',u,params={'q':'context:"'+ctx+'"','page_size':100})
 matches=[x for x in j['results'] if x['context']==ctx]
 if len(matches)!=1:res.append({'source':source,'status':'ambiguous','matches':len(matches)});continue
 x=matches[0]
 if x['target']!=old:res.append({'source':source,'status':'preserved','target':x['target']});continue
 req('PATCH',x['url'],json={'target':new,'state':20})
 check=req('GET',x['url'])
 res.append({'source':source,'target':check['target'],'verified':check['target']==new})
(o/'context-fixes.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');print(res)
