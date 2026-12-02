import json,time,re,keyring,requests
from pathlib import Path
D=Path(__file__).parent
p=D/'live-readback.json';d=json.loads(p.read_text())
fixes={
 'component::econet::issues::migrate_aux_heat::title':'Migrering av EcoNet-åtgärden set_aux_heat',
 'component::energyid::services::get_directive_schedule::description':'Returnerar det fullständiga aktuella schemat för de valda EnergyID-entiteterna för direktiv.'}
base='https://api.lokalise.com/api2/projects/130246255a974bd3b5e8a1.51616605';s=requests.Session();s.headers.update({'X-Api-Token':keyring.get_password('lokalise','api_token'),'Accept':'application/json','Content-Type':'application/json'});assert s.headers['X-Api-Token']
results=[]
for key,after in fixes.items():
 row=next(x for x in d['rows'] if x['key']==key);tid=row['swedish_translation_id'];before=row['swedish']
 assert sorted(re.findall(r'\{[^{}]+\}',before))==sorted(re.findall(r'\{[^{}]+\}',after))
 u=f'{base}/translations/{tid}';g=s.get(u,params={'cache_bust':time.time_ns()},timeout=45);g.raise_for_status();cur=g.json()['translation']['translation'];assert cur==before,(key,cur,before)
 r=s.put(u,json={'translation':after},timeout=45);r.raise_for_status();q=s.get(u,params={'cache_bust':time.time_ns()},timeout=45);q.raise_for_status();actual=q.json()['translation']['translation'];assert actual==after
 results.append({'key':key,'translation_id':tid,'before':before,'after':actual,'status':'saved-and-read-back'})
(D/'changes-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('saved and read back',len(results))
