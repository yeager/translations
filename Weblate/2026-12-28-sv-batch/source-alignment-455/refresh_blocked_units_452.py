import requests,time,json,collections,pathlib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
root=pathlib.Path('source-refresh-451');report=json.loads((root/'report.json').read_text())
keys=['openhangar/openhangar','meadowboard/web','rotorflight/rotorflight-configurator','pokemon-studio/pokemon-studio']
for key in keys:
 f=root/(key.replace('/','--')+'.json')
 if f.exists():rows=json.loads(f.read_text())
 else:
  url='https://hosted.weblate.org/api/translations/'+key+'/en/units/';params={'page_size':1000};rows=[]
  while url:
   for i in range(5):
    r=s.get(url,params=params,timeout=90)
    if r.status_code!=429:break
    delay=int(r.headers.get('Retry-After','60'))
    if delay>180:raise RuntimeError('Rate limited '+str(delay))
    time.sleep(delay+2)
   r.raise_for_status();j=r.json();rows.extend(j['results']);url=j['next'];params=None;time.sleep(3)
  f.write_text(json.dumps(rows,ensure_ascii=False))
 old=json.load(open('blocked-units-422/'+key.replace('/','--')+'.json'))['rows']
 a=collections.Counter((x.get('context') or '',x['source'][0],x['source'][1] if len(x['source'])>1 else '') for x in old)
 b=collections.Counter((x.get('context') or '',x['source'][0],x['source'][1] if len(x['source'])>1 else '') for x in rows)
 added=list((b-a).elements());removed=list((a-b).elements())
 report[key]={'old':sum(a.values()),'current':sum(b.values()),'added':added,'removed':removed}
 (root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(key,'old',sum(a.values()),'current',sum(b.values()),'added',len(added),'removed',len(removed),flush=True)
