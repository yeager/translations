import requests,time,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/'
projects='omniget helixscreen darktable musacad abstract-play libreget scanopy nextcloud-budget ferret yumaplayer openhangar openexpress neodb meadowboard curvemole rotorflight pokemon-studio'.split()
out={}
def get(url):
 for n in range(3):
  r=s.get(url,timeout=60)
  if r.status_code!=429:break
  wait=int(r.headers.get('Retry-After','60'))
  if wait>180:raise RuntimeError('Rate limit requires '+str(wait)+' seconds')
  time.sleep(wait+2)
 time.sleep(2.5)
 return r
for p in projects:
 out[p]={};url=base+'projects/'+p+'/components/'
 try:
  while url:
   r=get(url);r.raise_for_status();j=r.json()
   cs=j.get('results',[]) if isinstance(j,dict) else j
   for c in cs:
    slug=c['slug'];r=get(base+'translations/'+p+'/'+slug+'/sv/')
    if r.ok:
     d=r.json();out[p][slug]={'http':200,**{k:d.get(k) for k in ('total','translated','fuzzy','failing_checks')}}
    else:out[p][slug]={'http':r.status_code}
   url=j.get('next') if isinstance(j,dict) else None
 except (requests.RequestException,RuntimeError,ValueError) as e:
  out[p]['_error']=str(e)
 open('current-project-audit-442.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
 print(p,[(k,v.get('translated'),v.get('total'),v.get('http')) for k,v in out[p].items()],flush=True)
