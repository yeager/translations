import concurrent.futures,json
from pathlib import Path
import requests
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}; BASE='https://rest.api.transifex.com/'
resources=json.loads((D/'resources.json').read_text())
def all_(endpoint,params):
 u=BASE+endpoint;out=[]
 while u:
  x=requests.get(u,headers=H,params=params,timeout=60);x.raise_for_status();b=x.json();out.extend(b['data']);u=b.get('links',{}).get('next');params={}
 return out
def one(res):
 rid=res['id'];strings=all_('resource_strings',{'filter[resource]':rid});translations=all_('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in translations};out=[]
 for s in strings:
  t=tm.get(s['id']);sa=s['attributes'];ta=t['attributes'] if t else {};forms=ta.get('strings',{}) or {}
  out.append({'resource_id':rid,'resource':res['name'],'source_id':s['id'],'translation_id':t['id'] if t else None,'key':sa.get('key'),'context':sa.get('context'),'source_forms':sa.get('strings',{}),'target_forms':forms or None,'reviewed':ta.get('reviewed') if t else None,'translated':bool(any(forms.values()))})
 return out
out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for group in pool.map(one,resources): out.extend(group)
(D/'live-rows.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'resources':len(resources),'strings':len(out),'translated':sum(x['translated'] for x in out),'empty':sum(not x['translated'] for x in out),'reviewed':sum(x['reviewed'] is True for x in out)},ensure_ascii=False))
