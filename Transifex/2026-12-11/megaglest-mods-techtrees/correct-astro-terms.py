import concurrent.futures,json
from collections import defaultdict
from pathlib import Path
import requests
D=Path(__file__).parent;BASE='https://rest.api.transifex.com/'
T=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};BH={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
corrections={'call a decoy squad':'Kalla in en skentrupp','spying':'Spionera','stalker transport':'Stalker-transport'}
rows=json.loads((D/'live-rows.json').read_text())
ast=[r for r in rows if r['resource']=='astro_marines' and r['source_forms'].get('other') in corrections]
pairs={(r['key'],r['source_forms']['other']) for r in ast}
selected=[r for r in rows if (r['key'],r['source_forms'].get('other')) in pairs and r['translated']]
assert len(selected)==64,(len(selected),pairs)
def get_all(rid):
 u=BASE+'resource_translations';p={'filter[resource]':rid,'filter[language]':'l:sv'};out=[]
 while u:
  x=requests.get(u,headers=H,params=p,timeout=60);x.raise_for_status();d=x.json();out+=d['data'];u=d.get('links',{}).get('next');p={}
 return out
rids=sorted({r['resource_id'] for r in selected});live={}
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for group in pool.map(get_all,rids): live.update({x['id']:x for x in group})
for r in selected:
 cur=live[r['translation_id']];a=cur['attributes'];expected=corrections[r['source_forms']['other']]
 if a.get('reviewed') or (a.get('strings') or {}).get('other') not in {r['target_forms']['other'],expected}:
  raise RuntimeError(f"unexpected current translation {r['translation_id']}: {(a.get('strings') or {}).get('other')!r}")
byres=defaultdict(list)
for r in selected: byres[r['resource_id']].append(r)
for rid,group in byres.items():
 for start in range(0,len(group),50):
  chunk=group[start:start+50]
  payload={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':corrections[r['source_forms']['other']]}}} for r in chunk]}
  x=requests.patch(BASE+'resource_translations',headers=BH,json=payload,timeout=90);x.raise_for_status()
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for group in pool.map(get_all,rids): live.update({x['id']:x for x in group})
for r in selected:
 actual=(live[r['translation_id']]['attributes'].get('strings') or {}).get('other')
 if actual!=corrections[r['source_forms']['other']]: raise RuntimeError(f'readback mismatch: {r["translation_id"]} {actual!r}')
 r['target_forms']={'other':actual}
 if r['translation_id'] in {x['translation_id'] for x in json.loads((D/'apply-receipt.json').read_text())}:
  pass
# update proposal and refreshed snapshot
pfile=D/'proposal-astro-marines.json';props=json.loads(pfile.read_text());props.update(corrections);pfile.write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n')
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Update receipt and plan targets
for fname in ['apply-receipt.json','apply-plan.json']:
 p=D/fname;data=json.loads(p.read_text())
 for x in data:
  if x['source'] in corrections:x['target']=corrections[x['source']]
  if x.get('translation_id') in {r['translation_id'] for r in selected}:x['target']=corrections[next(r['source_forms']['other'] for r in selected if r['translation_id']==x['translation_id'])]
 p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'corrected_rows':len(selected),'resources':len(rids),'readback_exact':True,'terms':corrections},ensure_ascii=False))
