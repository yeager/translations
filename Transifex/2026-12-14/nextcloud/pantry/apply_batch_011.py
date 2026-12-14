import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent
batch=json.load(open(p/'pantry-reviewed-batch-011-review.json'))['rows']
previous=json.load(open(p/'pantry-reviewed-batch-011.json'))
old_changes={c['source_id']:c for c in previous['changes']}
T=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
changes=[]
for row in batch:
 old=row['original_target'].copy() if 'original_target' in row else None
 live=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); live.raise_for_status(); before=live.json()['data']['attributes']['strings']
 if before!=row['target']:
  q=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}},timeout=60); q.raise_for_status()
  changes.append({'source_id':row['source_id'],'source':row['source'],'old':before,'new':row['target']})
 check=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); check.raise_for_status(); got=check.json()['data']['attributes']['strings']; assert got==row['target'],row['source_id']; row['reviewed']=True; row['verified_readback']=True
# Preserve original targets when the run is repeated; report final diff from pre-review values.
for c in changes:
 if c['source_id'] in old_changes: c['old']=old_changes[c['source_id']]['old']
out={'resource':'pantry','review_date':'2026-12-14','batch_number':11,'row_count':len(batch),'changed_count':len(changes),'reviewed_flag_set':False,'rows':batch,'changes':changes}
(p/'pantry-reviewed-batch-011.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'changed':len(changes)},ensure_ascii=False))
