import json
from pathlib import Path
import requests
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
BASE='https://rest.api.transifex.com/'
def get_all(endpoint,params):
    url=BASE+endpoint;out=[]
    while url:
        r=requests.get(url,headers=H,params=params,timeout=60);r.raise_for_status();body=r.json();out.extend(body['data']);url=body.get('links',{}).get('next');params=None
    return out
PROJECT='o:megaglest:p:megaglest'
resources=get_all('resources',{'filter[project]':PROJECT})
stats=get_all('resource_language_stats',{'filter[project]':PROJECT,'filter[language]':'l:sv'})
rows=[]
for res in resources:
    rid=res['id'];strings=get_all('resource_strings',{'filter[resource]':rid});translations=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
    tmap={x['relationships']['resource_string']['data']['id']:x for x in translations}
    for s in strings:
        t=tmap.get(s['id']);sa=s['attributes'];ta=t['attributes'] if t else {}
        rows.append({'resource_id':rid,'resource':res['attributes'].get('name'), 'source_id':s['id'],'translation_id':t['id'] if t else None,'key':sa.get('key'),'context':sa.get('context'),'source_forms':sa.get('strings',{}),'target_forms':ta.get('strings',{}),'reviewed':ta.get('reviewed') if t else None,'translated':bool(t and any((ta.get('strings') or {}).values()))})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'resources.json').write_text(json.dumps([{'id':x['id'],'name':x['attributes'].get('name')} for x in resources],ensure_ascii=False,indent=2)+'\n')
(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'project':PROJECT,'resources':len(resources),'records':len(rows),'translated':sum(x['translated'] for x in rows),'empty':sum(not x['translated'] for x in rows),'reviewed':sum(x['reviewed'] is True for x in rows),'pluralized':sum(len(x['source_forms'])>1 for x in rows)},ensure_ascii=False))
