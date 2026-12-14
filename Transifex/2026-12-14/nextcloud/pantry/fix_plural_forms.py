import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; rows=json.load(open(p/'pantry-live-joined.json'))
fixes={
 'f1e1a322aee160917d934096eb343018':{'one':'Inte kopplad: %n matchning, välj en','other':'Inte kopplad: %n matchningar, välj en'},
 'd9337d5c23d03fc4ecc4e4cda104fc9d':{'one':'{item} motsvarar %n objekt på {checklist}. Välj ett att koppla.','other':'{item} motsvarar %n objekt på {checklist}. Välj ett att koppla.'},
 'e140103bf87518b7aa8645aa90ea9db3':{'one':'Lägg till %n objekt','other':'Lägg till %n objekt'},
 '628587b9b7374645d02eeac7647b11ab':{'one':'Inte kopplad · %n matchning, välj en','other':'Inte kopplad · %n matchningar, välj en'},
}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for row in rows:
 sid=row['source_id'].split(':s:')[1]
 if sid not in fixes: continue
 original=row['target'].copy(); target=original.copy(); target.update(fixes[sid]); rid=row['translation_id']
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':target}}},timeout=60);q.raise_for_status()
 q=s.get('https://rest.api.transifex.com/resource_translations/'+rid,headers=h,timeout=60);q.raise_for_status(); got=q.json()['data']['attributes']['strings'];assert got==target
 changes.append({'source_id':row['source_id'],'translation_id':rid,'source_forms':row['source'],'old':original,'new':got,'verified_readback':True})
assert len(changes)==4
(p/'pantry-retroactive-plural-form-fixes.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','readback_verified':True,'changes':changes,'reason':'Ensure singular and plural targets follow the reviewed terminology and wording.'},ensure_ascii=False,indent=2)+'\n')
print('plural strings corrected and read back:',len(changes),'forms:',sum(len(x['new']) for x in changes))
