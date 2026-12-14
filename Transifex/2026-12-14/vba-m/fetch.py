import json
from pathlib import Path
import requests
D=Path(__file__).parent
rid='o:visualboyadvance-m:p:vba-m:r:translations'
# Resolve actual resource id from project rather than assume stable slug.
env=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip().strip('"\'') for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def getall(ep,params):
 u='https://rest.api.transifex.com/'+ep; out=[]
 while u:
  r=s.get(u,params=params if '?' not in u else None,timeout=60); r.raise_for_status(); d=r.json(); out.extend(d.get('data',[])); u=d.get('links',{}).get('next'); params=None
 return out
inventory=json.loads(Path('/home/yeager/Dokument/ChatGPT/l10n/transifex-membership-inventory.json').read_text())
p=next(x for x in inventory['projects'] if x['attributes'].get('slug')=='vba-m')
resources=getall('resources',{'filter[project]':p['id']})
print('project',p['id'],'resources',[(x['id'],x['attributes']['name'],x['attributes']['string_count']) for x in resources])
r=resources[0];rid=r['id']
src=getall('resource_strings',{'filter[resource]':rid})
tgt=getall('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
(D/'project.json').write_text(json.dumps(p,ensure_ascii=False,indent=2))
(D/'resource.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
(D/'source-strings.json').write_text(json.dumps(src,ensure_ascii=False,indent=2))
(D/'translations-before.json').write_text(json.dumps(tgt,ensure_ascii=False,indent=2))
sm={x['id']:x for x in src}; tm={x['relationships']['resource_string']['data']['id']:x for x in tgt}
rows=[]
for x in src:
 y=tm.get(x['id']); a=x['attributes']; ta=(y or {}).get('attributes',{}); rows.append({'id':x['id'],'key':a.get('key'),'context':a.get('context'),'developer_comment':a.get('developer_comment'),'occurrences':a.get('occurrences'),'target_id':(y or {}).get('id'),'target':ta.get('strings',{}).get('other') if isinstance(ta.get('strings'),dict) else ta.get('strings'),'reviewed':ta.get('reviewed'),'proofread':ta.get('proofread')})
(D/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('source',len(src),'translations',len(tgt),'missing',sum(not (x['target'] or '').strip() for x in rows))
for x in rows:
 if not (x['target'] or '').strip(): print(json.dumps(x,ensure_ascii=False))
