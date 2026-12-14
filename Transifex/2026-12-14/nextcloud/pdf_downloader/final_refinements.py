import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent;x=json.load(open(p/'pdf_downloader-reviewed.json'));srcs={'Password needs to contain at least one lower and one upper case character.','Page label width fraction'};token=next(z.split('=',1)[1] for z in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if z.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};s=requests.Session();s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)));updates=[]
for r in x['rows']:
 if r['source'].get('other') not in srcs:continue
 u='https://rest.api.transifex.com/resource_translations/'+r['translation_id'];q=s.get(u,headers=h,timeout=60);q.raise_for_status()
 if q.json()['data']['attributes']['strings']!=r['target']:
  q=s.patch(u,headers=h,json={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target']}}},timeout=60);q.raise_for_status()
 q=s.get(u,headers=h,timeout=60);q.raise_for_status();assert q.json()['data']['attributes']['strings']==r['target'];updates.append({'source_id':r['source_id'],'target':r['target'],'verified_readback':True})
rb=json.load(open(p/'pdf_downloader-readback.json'));mp={a['source_id']:a for a in rb}
for a in updates:mp[a['source_id']].update(a)
(p/'pdf_downloader-readback.json').write_text(json.dumps(list(mp.values()),ensure_ascii=False,indent=2)+'\n');print('readback',len(updates))
