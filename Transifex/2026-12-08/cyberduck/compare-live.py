import json,csv,time,concurrent.futures
from pathlib import Path
import requests,polib
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
# Current project inventory is used to avoid querying unrelated organizations.
status=Path('translations/Transifex/2026-12-08/resource-status-01.csv')
resources=[]
with status.open(encoding='utf-8-sig',newline='') as f:
 for r in csv.DictReader(f):
  if r['project_id']=='o:cyberduck:p:cyberduck':resources.append(r['resource_id'])
print('resources',len(resources),flush=True)
def get_resource(rid):
 u='https://rest.api.transifex.com/resource_strings';params={'filter[resource]':rid};strings=[]
 while u:
  for attempt in range(10):
   x=requests.get(u,headers=H,params=params if u.endswith('resource_strings') else None,timeout=60)
   if x.status_code==429:
    delay=int(x.headers.get('Retry-After','5'))+attempt;print('429 strings; wait',delay,flush=True);time.sleep(delay);continue
   x.raise_for_status();break
  d=x.json();strings.extend(d['data']);u=d.get('links',{}).get('next');params=None
 u='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};translations=[]
 while u:
  for attempt in range(10):
   x=requests.get(u,headers=H,params=params if u.endswith('resource_translations') else None,timeout=60)
   if x.status_code==429:
    delay=int(x.headers.get('Retry-After','5'))+attempt;print('429 translations; wait',delay,flush=True);time.sleep(delay);continue
   x.raise_for_status();break
  d=x.json();translations.extend(d['data']);u=d.get('links',{}).get('next');params=None
 tmap={x['relationships']['resource_string']['data']['id']:x for x in translations};out=[]
 for s in strings:
  t=tmap.get(s['id']);a=s['attributes'];ta=t['attributes'] if t else {}; ta=ta or {}
  out.append({'resource':rid,'resource_string_id':s['id'],'id':t['id'] if t else None,'source':a.get('strings',{}).get('other') or a.get('key',''),'context':a.get('context'),'translation':(ta.get('strings') or {}).get('other'),'reviewed':ta.get('reviewed')})
 return out
partial=D/'current-partial.json'
allrows=json.loads(partial.read_text()) if partial.exists() else []
done={r['resource'] for r in allrows};pending=[rid for rid in resources if rid not in done]
print('already fetched',len(done),'remaining',len(pending),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,out in enumerate(ex.map(get_resource,pending),1):
  allrows+=out; partial.write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n'); print('fetched remaining resource',i,'/',len(pending), 'rows',len(allrows),flush=True)
old=polib.pofile('translations/Cyberduck/cyberduck-sv-reviewed-20261126.po');oldmap={e.msgctxt:e for e in old if e.msgctxt}
for r in allrows:
 e=oldmap.get(r['id']);r['previous_source']=e.msgid if e else None;r['previous_translation']=e.msgstr if e else None
 r['same_id']=e is not None;r['source_unchanged']=e.msgid==r['source'] if e else False;r['translation_unchanged']=e.msgstr==r['translation'] if e else False
(D/'current.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
changed=[r for r in allrows if not (r['same_id'] and r['source_unchanged'] and r['translation_unchanged'])]
(D/'delta-from-20261126.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2)+'\n')
print('CURRENT',len(allrows),'empty',sum(not r['translation'] for r in allrows),'reviewed',sum(r['reviewed'] is True for r in allrows),'unchanged archive',len(allrows)-len(changed),'delta',len(changed))
for i,r in enumerate(changed,1):print(f"{i:03d} [{r['resource'].rsplit(':',1)[-1]}] {r['id']} SRC={r['source']!r} OLD={r['previous_translation']!r} LIVE={r['translation']!r} CTX={r['context']!r}")
