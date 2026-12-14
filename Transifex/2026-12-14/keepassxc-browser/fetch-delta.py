import json,requests
from pathlib import Path
D=Path(__file__).parent
p=next(x for x in json.loads(Path('/home/yeager/Dokument/ChatGPT/l10n/transifex-membership-inventory.json').read_text())['projects'] if x['attributes'].get('slug')=='keepassxc-browser')
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})
def getall(url,params=None):
 out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status(); d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
resources=getall('https://rest.api.transifex.com/resources',{'filter[project]':p['id']}); result=[]
for res in resources:
 src=getall('https://rest.api.transifex.com/resource_strings',{'filter[resource]':res['id']}); trg=getall('https://rest.api.transifex.com/resource_translations',{'filter[resource]':res['id'],'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in trg};rows=[]
 for x in src:
  a=x['attributes'];y=tm.get(x['id']);ta=(y or {}).get('attributes',{});v=ta.get('strings') or {}; rows.append({'id':x['id'],'key':a.get('key'),'source':a.get('string',''),'context':a.get('context'),'comment':a.get('developer_comment'),'target_id':(y or {}).get('id'),'target':v.get('other','') if isinstance(v,dict) else v,'reviewed':ta.get('reviewed'),'proofread':ta.get('proofread')})
 result.append({'resource':res,'rows':rows,'source_raw':src,'translation_raw':trg})
(D/'live-snapshot.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
backup=Path('/home/yeager/Dokument/ChatGPT/l10n/translations/Transifex/2026-12-08/backup-work/Transifex/2026-12-08/KeePassXC-Browser')
for one in result:
 name=one['resource']['attributes']['name'];sub='messagesjson_1' if name.endswith('_1') else 'messagesjson'; old=json.loads((backup/sub/'rows.json').read_text()); old_ids={x['id'] for x in old};old_map={x['id']:x for x in old}; added=[x for x in one['rows'] if x['id'] not in old_ids]; changed=[(x,old_map[x['id']]) for x in one['rows'] if x['id'] in old_map and (x['source']!=old_map[x['id']]['source'] or x['target']!=old_map[x['id']]['target'])]
 print(name,'current',len(one['rows']),'previous',len(old),'new',len(added),'existing-diff',len(changed),'blank',sum(not (x['target']or'').strip() for x in one['rows']))
 for x in added: print('NEW',json.dumps(x,ensure_ascii=False))
 for x,o in changed: print('DIFF',json.dumps({'source':x['source'],'old-reviewed':o['target'],'current':x['target']},ensure_ascii=False))
