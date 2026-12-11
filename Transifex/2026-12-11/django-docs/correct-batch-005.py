import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
D=Path(__file__).parent; T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN=')); BASE='https://rest.api.transifex.com'; H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}; S=requests.Session(); items=json.load(open(D/'batch-005-proposal.json')); old={x['id']:x for x in json.load(open(D/'batch-005-api-readback.json'))}
def get(x):
 r=S.get(BASE+'/resource_translations/'+x['id'],params={'include':'resource_string'},headers=H,timeout=60);r.raise_for_status(); b=r.json(); a=b['data']['attributes']; inc={z['id']:z for z in b.get('included',[])};sid=b['data']['relationships']['resource_string']['data']['id'];src=(inc[sid]['attributes'].get('strings') or {}).get('other');return {'id':x['id'],'source':src,'target':a.get('strings') or {},'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
with ThreadPoolExecutor(max_workers=6) as pool: before=list(pool.map(get,items))
for x,b in zip(items,before):
 if b['source']!=x['source'] or (b['target'] or {}).get('other')!=old[x['id']]['target']:raise SystemExit('Live state changed; abort '+x['id'])
(D/'batch-005-correction-preflight.json').write_text(json.dumps(before,ensure_ascii=False,indent=2)+'\n')
body={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in items]};r=S.patch(BASE+'/resource_translations',headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'},json=body,timeout=120);r.raise_for_status();(D/'batch-005-correction-api-response.json').write_text(json.dumps(r.json(),ensure_ascii=False,indent=2)+'\n')
def verify(x):
 r=S.get(BASE+'/resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=(a.get('strings') or {}).get('other');
 if v!=x['target']:raise SystemExit('Mismatch '+x['id'])
 return {'id':x['id'],'source':x['source'],'target':v,'reviewed':a.get('reviewed'),'fuzzy':a.get('fuzzy')}
with ThreadPoolExecutor(max_workers=6) as pool: after=list(pool.map(verify,items))
(D/'batch-005-api-readback.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n');print('Corrected and independently verified',len(after),'rows')
