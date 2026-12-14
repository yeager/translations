import json,pathlib,requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
p=pathlib.Path(__file__).parent
row=next(r for r in json.load(open(p/'passman-live-joined.json')) if r['source'].get('other')=='No expiration date set')
target={'other':'Inget utgångsdatum har angetts'}
rationale='Vid eftergranskning blev det tydligt att ”satt” är onaturligt i denna statusetikett. Den idiomatiska svenska formuleringen är ”Inget utgångsdatum har angetts”.'
token=next(x.split('=',1)[1] for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session();s.mount('https://',HTTPAdapter(max_retries=Retry(total=6,connect=6,read=6,status=6,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=frozenset(['GET','PATCH']),respect_retry_after_header=True)))
url='https://rest.api.transifex.com/resource_translations/'+row['translation_id'];q=s.get(url,headers=h,timeout=60);q.raise_for_status();old=q.json()['data']['attributes']['strings'];assert old==row['target']
q=s.patch(url,headers=h,json={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':target}}},timeout=60);q.raise_for_status()
q=s.get(url,headers=h,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];assert a['strings']==target
out={'resource_id':'o:nextcloud:p:nextcloud:r:passman','source_id':row['source_id'],'translation_id':row['translation_id'],'source':row['source'],'old':old,'new':target,'rationale':rationale,'api_readback':a['strings'],'reviewed_flag':a.get('reviewed'),'verified_readback':True,'review_date':'2026-12-14'}
(p/'passman-retroactive-fix-001.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print({'source_id':row['source_id'],'old':old,'new':a['strings'],'readback':True})
