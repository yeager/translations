import json,time,requests
from pathlib import Path
D=Path('/tmp/stellarium-core-work-20261211');D.mkdir(exist_ok=True)
e={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);e[k]=v.strip().strip('"').strip("'")
h={'Authorization':'Bearer '+e['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com';rid='o:stellarium:p:stellarium:r:po-stellarium-stellarium-pot--master'
body={'data':{'type':'resource_translations_async_downloads','attributes':{'callback_url':None,'content_encoding':'text','file_type':'default'},'relationships':{'resource':{'data':{'type':'resources','id':rid}},'language':{'data':{'type':'languages','id':'l:sv'}}}}}
r=requests.post(base+'/resource_translations_async_downloads',headers=h,json=body,timeout=120);r.raise_for_status();d=r.json()['data'];(D/'download-job-terminology-followup.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');url=d.get('links',{}).get('self') or base+'/resource_translations_async_downloads/'+d['id']
for attempt in range(180):
 q=requests.get(url,headers=h,timeout=120,allow_redirects=False)
 if q.status_code==303:
  f=requests.get(q.headers['Location'],timeout=180);f.raise_for_status();(D/'stellarium-core-after-terminology-followup.sv.po').write_bytes(f.content);print('downloaded',len(f.content),'bytes');break
 q.raise_for_status();status=q.json()['data']['attributes']['status']
 if status=='failed':raise RuntimeError(q.text)
 if attempt%10==0:print('status',status,'attempt',attempt,flush=True)
 time.sleep(2)
else:raise TimeoutError('download did not finish')
