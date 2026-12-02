import json,time
from pathlib import Path
import keyring,requests
D=Path(__file__).parent
p=D/'live-readback.json'; data=json.loads(p.read_text())
fix={'component::any_list::config::step::reauth_confirm::description':'Ange e-postadress och lösenord för ditt AnyList-konto. Om e-postadressen har ändrats från {email} anger du den nya.'}
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605'
s=requests.Session();s.headers.update({'X-Api-Token':keyring.get_password('lokalise','api_token'),'Accept':'application/json','Content-Type':'application/json'});assert s.headers['X-Api-Token']
results=[]
for i,row in enumerate(data['rows'],1):
 key=row['key']; tid=row['swedish_translation_id']; before=row['swedish']; after=fix.get(key,before)
 current=s.get(f'{base}/translations/{tid}',params={'cache_bust':time.time_ns()},timeout=45);current.raise_for_status();tr=current.json()['translation']
 assert tr['translation']==before,(key,'precondition changed',tr['translation'],before)
 payload={'translation':after,'is_unverified':False,'is_reviewed':True}
 update=s.put(f'{base}/translations/{tid}',json=payload,timeout=45);update.raise_for_status();time.sleep(.12)
 verify=s.get(f'{base}/translations/{tid}',params={'cache_bust':time.time_ns()},timeout=45);verify.raise_for_status();actual=verify.json()['translation']
 assert actual['translation']==after and actual.get('is_reviewed') is True and actual.get('is_unverified') is False,(key,actual)
 results.append({'key':key,'translation_id':tid,'before':before,'after':after,'reviewed':actual['is_reviewed'],'unverified':actual['is_unverified'],'status':'saved-and-read-back' if after!=before else 'reviewed-and-read-back'})
 if i%20==0: (D/'save-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n');print(i,'/',len(data['rows']),flush=True)
(D/'save-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('complete',len(results),'changed',sum(x['before']!=x['after'] for x in results),'reviewed',sum(x['reviewed'] for x in results),'unverified',sum(x['unverified'] for x in results))
