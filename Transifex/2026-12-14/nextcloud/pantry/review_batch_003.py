import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent; allrows=json.loads((p/'pantry-live-joined.json').read_text())
prior={x['id'].removesuffix(':other') for x in json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))}
for n in (1,2): prior.update(x['translation_id'] for x in json.load(open(p/f'pantry-reviewed-batch-{n:03}.json'))['rows'])
remaining=[x for x in allrows if x['translation_id'] not in prior]; batch=remaining[:40]; assert len(batch)==40
fixes={
 '626e1816d9511cedfb8dc223cb55a00c':'Tillbaka till checklistorna',
 '095d9629fdec3c7ad3fdd401bd30bf0c':'Åtgärder för checklistan',
 '631135f2f34f4bbc0cb9b6a32988646f':'Ta bort checklistan',
 'b59856dc69451c9127a0c71b60a4b205':'Ta bort checklistan permanent',
 'e24a0207dfaf7a804944891f75d9165c':'Det här tar permanent bort alla checklistor i papperskorgen och alla objekt i dem. Det går inte att ångra.',
 'edf7ab0eca4a92e03c06202a10d3633d':'Checklistan arkiverades',
 'd7edb998a4e92207e8b93bb016cf087a':'Checklistan återställdes från arkivet',
 '6d584b810fa4cf5a4002c1f7eef1dbe4':'Papperskorg för mallar',
 '0132e3f3e3442935cf87c1099c8d2761':'Tillbaka till mallarna',
 'b26cfaa13c4a7712661a06d0db071782':'Åtgärder för mallen',
 '1f8cc127cda5d901093f8c48f1a696b2':'Ta bort mallen',
 'd6942e50764167fd32249ab9dfbcb4d6':'Ta bort mallen permanent',
 '1deb6738b85f5caa44d6e5ea7c800e26':'Inga mallar ännu',
 '93f25848f6621b4958887d996dcf79b1':'Det här tar permanent bort alla mallar i papperskorgen och alla objekt i dem. Det går inte att ångra.',
 '0a4b448d3dd8c8be17bd70876958c0eaa':'Mallen arkiverades',
 '3e2eea087e13eb9fad3ce71e55c44eaa':'Mallen återställdes från arkivet',
}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changed=[]
for row in batch:
 sid=row['source_id'].split(':s:')[1]
 if sid not in fixes: continue
 old=row['target'].copy(); row['target']['other']=fixes[sid]
 rr=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}},timeout=60); rr.raise_for_status(); changed.append({'source_id':row['source_id'],'source':row['source']['other'],'old':old.get('other'),'new':fixes[sid]})
for row in batch:
 rr=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); rr.raise_for_status(); got=rr.json()['data']['attributes']['strings']; assert got==row['target'],(row['source'],got,row['target']); row['reviewed']=True; row['verified_readback']=True
(p/'pantry-reviewed-batch-003.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':3,'row_count':len(batch),'changed_count':len(changed),'reviewed_flag_set':False,'rows':batch,'changes':changed},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changed),'keys':[x['source'] for x in changed]},ensure_ascii=False))
