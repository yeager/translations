import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; rows=json.load(open(p/'pantry-live-joined.json'))
fixes={
 '228636c07d72c9969d0fde87b02b1f46':'Alla lager',
 'e200844e70f039e59634c94bcb6c017a':'Varor från alla lager i det här hemmet.',
}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for row in rows:
 sid=row['source_id'].split(':s:')[1]
 if sid not in fixes: continue
 original=row['target'].copy(); target=original.copy(); target['other']=fixes[sid]
 rid=row['translation_id']; q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':target}}},timeout=60);q.raise_for_status()
 q=s.get('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,timeout=60);q.raise_for_status(); got=q.json()['data']['attributes']['strings']; assert got==target
 changes.append({'source_id':row['source_id'],'translation_id':rid,'source':row['source']['other'],'old':original,'new':got,'verified_readback':True,'rationale':'Terminologisk samordning: Pantry-listtypen översätts som Lager i samma resurs.'})
assert len(changes)==2
(p/'pantry-retroactive-terminology-fixes.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','changes':changes,'readback_verified':True},ensure_ascii=False,indent=2)+'\n')
print('corrected and read back',len(changes),'terminology rows')
