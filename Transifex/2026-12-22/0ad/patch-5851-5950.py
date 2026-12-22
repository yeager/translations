import json
from pathlib import Path
import requests
root=Path(__file__).parent; allrows=json.loads((root/'project-live-rows.json').read_text())
token=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
fixes={5855:'Kejserliga ministeriet',5856:'Träna de nio ministrarna. Utöva territoriell kontroll. Forska fram en rad kraftfulla administrativa teknologier.',5896:'Utövar territoriell kontroll.',5927:'Träna helare och Apedemaks mästarenheter samt forska fram läkningstekniker.',5928:'Apedemaks tempel',5931:'Träna Amons mästarenheter och elithelare. Forska fram läkningstekniker.',5932:'Amons tempel'};out=[]
for n,t in fixes.items():
 r=allrows[n-1];rid=r['translation_id'];g=s.get('https://rest.api.transifex.com/resource_translations/'+rid,timeout=45);g.raise_for_status();d=g.json()['data'];a=d['attributes'];old=a.get('strings') or {}
 if old!=r['target_forms']:raise RuntimeError(f'Guard mismatch {n}: {old}')
 new={**old,'other':t};q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':new}}},timeout=45);q.raise_for_status();v=s.get('https://rest.api.transifex.com/resource_translations/'+rid,timeout=45);v.raise_for_status();va=v.json()['data']['attributes'];got=va.get('strings') or {}
 if got!=new:raise RuntimeError(f'Readback mismatch {n}: {got}')
 out.append({'order':n,'id':rid,'source_forms':r['source_forms'],'old_target_forms':old,'target_forms':new,'readback_forms':got,'reviewed_flag':va.get('reviewed')})
(root/'5851-5950-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('saved and GET-verified',len(out))
