import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent
batch=json.load(open(p/'pantry-reviewed-batch-021-proposals.json'))['rows']
token=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for row in batch:
 target=row['target']; q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); q.raise_for_status(); before=q.json()['data']['attributes']['strings']
 if before!=target:
  q=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':target}}},timeout=60); q.raise_for_status(); changes.append({'source_id':row['source_id'],'source':row['source'],'old':before,'new':target})
 q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); q.raise_for_status(); assert q.json()['data']['attributes']['strings']==target, row['source_id']
 row['verified_readback']=True
(p/'pantry-reviewed-batch-021.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':21,'row_count':len(batch),'changed_count':len(changes),'reviewed_flag_set':False,'rows':batch,'changes':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changes),'readback_verified':len(batch)}))
