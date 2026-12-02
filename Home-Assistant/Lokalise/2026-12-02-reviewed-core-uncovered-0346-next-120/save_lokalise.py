import json, re, time
from pathlib import Path
import keyring, requests
D=Path(__file__).parent
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605'
s=requests.Session(); s.headers.update({'X-Api-Token':keyring.get_password('lokalise','api_token'),'Accept':'application/json','Content-Type':'application/json'})
assert s.headers['X-Api-Token']
proposals=json.loads((D/'proposals.json').read_text())
owner=json.loads((D/'shared-reference-owner-proposal.json').read_text())
# Resolve the shared owner translation ID directly from the live key record.
r=s.get(f"{base}/keys/{owner['key_id']}",params={'include_translations':1,'cache_bust':time.time_ns()},timeout=45); r.raise_for_status()
z=r.json()['key']; tr={x['language_iso']:x for x in z['translations']}; sv=tr['sv']
assert z['key_name']['other']==owner['key']
owner['translation_id']=str(sv['translation_id']); owner['en']=tr['en']['translation']
assert owner['en']=='Invalid hostname or IP address'
proposals.append(owner)
ph=lambda x:sorted(re.findall(r'\{[^{}]+\}',x or ''))
for i,x in enumerate(proposals,1):
 assert ph(x['before'])==ph(x['after']),(x['key'],'placeholder mismatch')
 g=s.get(f"{base}/translations/{x['translation_id']}",params={'cache_bust':time.time_ns()},timeout=45); g.raise_for_status()
 current=g.json()['translation']['translation']
 assert current==x['before'],(x['key'],'current value differs from reviewed precondition',current,x['before'])
 if current!=x['after']:
  p=s.put(f"{base}/translations/{x['translation_id']}",json={'translation':x['after']},timeout=45); p.raise_for_status()
  time.sleep(.35)
 q=s.get(f"{base}/translations/{x['translation_id']}",params={'cache_bust':time.time_ns()},timeout=45); q.raise_for_status()
 actual=q.json()['translation']['translation']; assert actual==x['after'],(x['key'],actual,x['after'])
 x['readback']=actual; x['status']='saved-and-read-back'
 (D/'changes-readback.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n')
 print(f"{i}/{len(proposals)} saved and read back: {x['key']}",flush=True)
