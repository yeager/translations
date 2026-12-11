import json
from pathlib import Path
import requests

D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
BASE='https://rest.api.transifex.com/'
PROJECT='o:django:p:django-docs'
S=requests.Session()
def all_pages(endpoint,params):
 url=BASE+endpoint;out=[]
 while url:
  r=S.get(url,headers=H,params=params,timeout=90);r.raise_for_status();body=r.json();out.extend(body.get('data',[]));url=body.get('links',{}).get('next');params=None
 return out
resources=all_pages('resources',{'filter[project]':PROJECT})
stats=all_pages('resource_language_stats',{'filter[project]':PROJECT,'filter[language]':'l:sv'})
rows=[]
for st in stats:
 if not st['attributes'].get('untranslated_strings'):continue
 rid=st['relationships']['resource']['data']['id'];url=BASE+'resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv','filter[translated]':'false','include':'resource_string','limit':'1000'}
 while url:
  r=S.get(url,headers=H,params=params,timeout=90);r.raise_for_status();body=r.json();included={x['id']:x for x in body.get('included',[])}
  for x in body.get('data',[]):
   sid=x['relationships']['resource_string']['data']['id'];src=included[sid]['attributes']
   rows.append({'id':x['id'],'resource_id':rid,'source_id':sid,'source_forms':src.get('strings',{}),'key':src.get('key'),'context':src.get('context'),'target_forms':x['attributes'].get('strings')})
  url=body.get('links',{}).get('next');params=None
(D/'resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2)+'\n')
(D/'stats-after.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
(D/'live-untranslated-after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(f'{len(resources)} resources; {sum(x["attributes"]["total_strings"] for x in stats)} total strings; {len(rows)} untranslated')
