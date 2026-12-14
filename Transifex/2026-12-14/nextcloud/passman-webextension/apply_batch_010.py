import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'passman-webextension-reviewed-batch-010-proposals.json'))['rows'];token=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};s=requests.Session();s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)));changes=[];readback=[];patches=0
for row in rows:
 url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];q=s.get(url,headers=h,timeout=60);q.raise_for_status();before=q.json()['data']['attributes']['strings']
 if before!=row['target']:
  q=s.patch(url,headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':row['target']}}},timeout=60);q.raise_for_status();patches+=1
 q=s.get(url,headers=h,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes'];actual=attrs['strings']
 if actual!=row['target']:raise RuntimeError(row['source_id'])
 row['verified_readback']=True;readback.append({'source_id':row['source_id'],'translation_id':row['translation_id'],'source':row['source'],'target':actual,'reviewed_flag':attrs.get('reviewed'),'verified_readback':True})
 if before!=actual:changes.append({'source_id':row['source_id'],'source':row['source'],'old':before,'new':actual})
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':10,'row_count':len(rows),'form_count':sum(len(r['source']) for r in rows),'changed_count':len(changes),'api_patch_count':patches,'reviewed_flag_set':False,'readback_verified':len(readback),'rows':rows,'changes':changes};(p/'passman-webextension-reviewed-batch-010.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');(p/'passman-webextension-reviewed-batch-010-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['row_count','changed_count','api_patch_count','readback_verified']}))
