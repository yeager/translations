import json,time,keyring,requests
from pathlib import Path
D=Path(__file__).parent
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605';s=requests.Session();s.headers.update({'X-Api-Token':keyring.get_password('lokalise','api_token'),'Accept':'application/json','Content-Type':'application/json'});assert s.headers['X-Api-Token']
items=json.loads((D/'additional-reference-alias-proposals.json').read_text())
for x in items:
 g=s.get(f"{base}/translations/{x['translation_id']}",params={'cache_bust':time.time_ns()},timeout=45);g.raise_for_status();current=g.json()['translation']['translation'];assert current==x['before'],(x['key'],current)
 p=s.put(f"{base}/translations/{x['translation_id']}",json={'translation':x['after']},timeout=45);p.raise_for_status();time.sleep(.35)
 q=s.get(f"{base}/translations/{x['translation_id']}",params={'cache_bust':time.time_ns()},timeout=45);q.raise_for_status();actual=q.json()['translation']['translation'];assert actual==x['after']
 x['readback']=actual;x['status']='saved-and-read-back';print('saved and read back',x['key'],flush=True)
(D/'additional-reference-alias-readback.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
