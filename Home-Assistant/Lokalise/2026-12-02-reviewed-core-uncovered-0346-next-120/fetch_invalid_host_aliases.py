import json,time,keyring,requests
from pathlib import Path
D=Path(__file__).parent
ROOT=Path('.ha-core-dev-20261202/homeassistant/components')
INDEX=json.loads(Path('.ha_lokalise_key_order_20261127.json').read_text())
idx={x['key']:x for x in INDEX}
refs=[]
def walk(obj,path):
 if isinstance(obj,dict):
  for k,v in obj.items():walk(v,path+[k])
 elif isinstance(obj,list):
  for i,v in enumerate(obj):walk(v,path+[str(i)])
 elif isinstance(obj,str) and obj=='[%key:common::config_flow::error::invalid_host%]':refs.append(path)
for f in ROOT.glob('*/strings.json'):walk(json.loads(f.read_text()),[f.parent.name])
keys=sorted({'component::'+p[0]+'::'+'::'.join(p[1:]) for p in refs})
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605';s=requests.Session();s.headers.update({'X-Api-Token':keyring.get_password('lokalise','api_token'),'Accept':'application/json'});assert s.headers['X-Api-Token']
out=[];last=0
for key in keys:
 rec=idx.get(key)
 if not rec:out.append({'key':key,'missing_from_key_order':True});continue
 while time.monotonic()-last<1.1:time.sleep(.1)
 r=s.get(f"{base}/keys/{rec['key_id']}",params={'include_translations':1,'cache_bust':time.time_ns()},timeout=45);last=time.monotonic()
 if r.status_code==429:
  time.sleep(float(r.headers.get('Retry-After','10')));r=s.get(f"{base}/keys/{rec['key_id']}",params={'include_translations':1,'cache_bust':time.time_ns()},timeout=45)
 r.raise_for_status();z=r.json()['key'];trs={x['language_iso']:x for x in z['translations']}
 sv=trs.get('sv');en=trs.get('en')
 out.append({'key':key,'key_id':str(z['key_id']),'archived':z.get('is_archived'),'key_names':z.get('key_name'),'en':en.get('translation') if en else None,'translation_id':str(sv['translation_id']) if sv else None,'sv':sv.get('translation') if sv else None,'is_unverified':sv.get('is_unverified') if sv else None,'source_ref':'[%key:common::config_flow::error::invalid_host%]'})
(D/'invalid-host-aliases-live.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('aliases',len(out),'missing',sum('missing_from_key_order'in x for x in out),'archived',sum(bool(x.get('archived')) for x in out))
for x in out:print(x.get('key'),repr(x.get('sv')),x.get('archived'),x.get('translation_id'))
