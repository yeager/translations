import json,requests
from pathlib import Path
D=Path(__file__).parent
p=next(x for x in json.loads(Path('/home/yeager/Dokument/ChatGPT/l10n/transifex-membership-inventory.json').read_text())['projects'] if x['attributes'].get('slug')=='deepin-draw')
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})
def getall(url,params=None):
 out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status(); d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
resources=getall('https://rest.api.transifex.com/resources',{'filter[project]':p['id']});rows=[]
for res in resources:
 src=getall('https://rest.api.transifex.com/resource_strings',{'filter[resource]':res['id']});trg=getall('https://rest.api.transifex.com/resource_translations',{'filter[resource]':res['id'],'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in trg}
 for x in src:
  a=x['attributes'];y=tm.get(x['id']);ta=(y or {}).get('attributes',{});v=ta.get('strings') or {};rows.append({'id':x['id'],'target_id':(y or {}).get('id'),'resource':res['id'],'resource_name':res['attributes']['name'],'source':(a.get('strings')or{}).get('other',''),'key':a.get('key'),'context':a.get('context'),'comment':a.get('developer_comment'),'target':v.get('other',''),'reviewed':ta.get('reviewed'),'proofread':ta.get('proofread')})
D.joinpath('project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2));D.joinpath('resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2));D.joinpath('rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('resources',len(resources),'rows',len(rows),'untranslated',sum(not x['target'].strip() for x in rows),'reviewed',sum(x['reviewed'] is True for x in rows))
from collections import Counter
uniq={};
for x in rows:uniq.setdefault((x['source'],x['context']),[]).append(x)
print('unique source/context',len(uniq),'repeated copies',len(rows)-len(uniq),'blank unique',sum(not (v[0]['target'] or '').strip() for v in uniq.values()))
for i,x in enumerate(resources):print(x['id'],x['attributes']['name'],x['attributes']['string_count'])
