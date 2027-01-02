from pathlib import Path
import requests,json
p=Path(__file__).parent
s=requests.Session()
s.headers['Authorization']='Token '+(Path.home()/'.config/weblate/hosted.token').read_text().strip()
base='https://hosted.weblate.org'
u=base+'/api/translations/jasp/jaspbfpack-r/sv/units/'
expected={('difference',):['skillnad'],('Traceplot',):['Spårdiagram']}
r=s.get(u,params={'q':'state:fuzzy'},timeout=60);r.raise_for_status()
units=r.json()['results'];results=[]
for item in units:
 key=tuple(item['source'])
 if key not in expected:continue
 assert item['target']==expected[key] and item['state']==10
 url=item['url']
 assert url.startswith(base+'/api/units/')
 q=s.get(url,timeout=60);q.raise_for_status();current=q.json()
 assert current['source']==list(key) and current['target']==expected[key] and current['state']==10
 q=s.patch(url,json={'target':expected[key],'state':20},timeout=60)
 result={'source':list(key),'target':expected[key],'http':q.status_code}
 q.raise_for_status()
 q=s.get(url,timeout=60);q.raise_for_status();actual=q.json()
 result.update(verified=actual['target']==expected[key] and actual['state']==20,state=actual['state'])
 results.append(result)
assert len(results)==2
(p/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(results)
