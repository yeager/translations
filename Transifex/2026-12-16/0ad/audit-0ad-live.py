import json
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
import requests
BASE='https://rest.api.transifex.com'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json'})
def get_all(url,params=None):
 out=[];r=s.get(url,params=params,timeout=60);r.raise_for_status()
 while True:
  d=r.json();out+=d.get('data',[]); nxt=d.get('links',{}).get('next')
  if not nxt:break
  r=s.get(nxt,timeout=60);r.raise_for_status()
 return out
project='o:wildfire-games:p:0ad'
resources=get_all(BASE+'/resources',{'filter[project]':project})
sv=resources
print('live resource objects',len(resources),'scanning each for sv')
def fetch(r):
 rid=r['id'];ts=get_all(BASE+'/resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv','limit':1000})
 return {'resource':rid,'name':r.get('attributes',{}).get('name'),'total':len(ts),'source_total':r.get('attributes',{}).get('string_count'),'reviewed':sum(bool(t.get('attributes',{}).get('reviewed')) for t in ts),'empty':sum(not any((t.get('attributes',{}).get('strings') or {}).values()) for t in ts),'unreviewed_count':sum(not bool(t.get('attributes',{}).get('reviewed')) for t in ts),'unreviewed_ids':[t['id'] for t in ts if not t.get('attributes',{}).get('reviewed')],'untranslated_ids':[t['id'] for t in ts if not any((t.get('attributes',{}).get('strings') or {}).values())]}
results=[]
with ThreadPoolExecutor(max_workers=5) as pool:
 fs=[pool.submit(fetch,r) for r in sv]
 for f in as_completed(fs):results.append(f.result())
results.sort(key=lambda x:x['resource'])
out={'project':project,'language':'l:sv','resources':len(results),'total':sum(x['total'] for x in results),'reviewed':sum(x['reviewed'] for x in results),'empty':sum(x['empty'] for x in results),'unreviewed':sum(x['unreviewed_count'] for x in results),'missing_translation_slots':sum(max(0,(x['source_total'] or 0)-x['total']) for x in results),'resource_details':results}
Path('translations/Transifex/2026-12-16/0ad-live-status.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ('project','resources','total','reviewed','empty','unreviewed','missing_translation_slots')},ensure_ascii=False))
for x in results:
 if x['empty'] or x['unreviewed_count'] or x['total']!=(x['source_total'] or x['total']):print(x['resource'],x['total'],'/',x['source_total'],'reviewed',x['reviewed'],'empty',x['empty'])
