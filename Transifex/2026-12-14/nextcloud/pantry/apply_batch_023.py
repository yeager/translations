import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent
batch=json.load(open(p/'pantry-reviewed-batch-023-proposals.json'))['rows']
original={r['source_id']:r for r in json.load(open(p/'pantry-live-joined.json'))}
token=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
def asforms(value): return value if isinstance(value,dict) else {'other':value}
changes=[]
for row in batch:
 old=asforms(original[row['source_id']]['target']); new=asforms(row['target'])
 if any(old.get(k,old.get('other'))!=new.get(k,new.get('other')) for k in new):
  changes.append({'source_id':row['source_id'],'source':row['source'],'old':original[row['source_id']]['target'],'new':row['target']})
api_patch_count=0
for row in batch:
 target=row['target']; q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); q.raise_for_status(); before=q.json()['data']['attributes']['strings']
 if before!=target:
  q=s.patch('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':target}}},timeout=60); q.raise_for_status(); api_patch_count+=1
 q=s.get('https://rest.api.transifex.com/resource_translations/'+row['translation_id'],headers=h,timeout=60); q.raise_for_status(); assert q.json()['data']['attributes']['strings']==target, row['source_id']; row['verified_readback']=True
forms=sum(len(r['source']) if isinstance(r['source'],dict) else 1 for r in batch)
changed_forms=sum(sum(asforms(c['old']).get(k,asforms(c['old']).get('other'))!=asforms(c['new']).get(k,asforms(c['new']).get('other')) for k in asforms(c['new'])) for c in changes)
(p/'pantry-reviewed-batch-023.json').write_text(json.dumps({'resource':'pantry','review_date':'2026-12-14','batch_number':23,'row_count':len(batch),'verified_form_count':forms,'changed_count':len(changes),'changed_form_count':changed_forms,'api_patch_count':api_patch_count,'reviewed_flag_set':False,'rows':batch,'changes':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(batch),'forms':forms,'changed':len(changes),'changed_forms':changed_forms,'api_patch_count':api_patch_count,'readback_verified':len(batch)}))
