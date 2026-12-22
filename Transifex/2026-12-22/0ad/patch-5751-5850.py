import json
from pathlib import Path
import requests
root=Path('/home/yeager/.codex/worktrees/tx-review-20261222/Transifex/2026-12-22/0ad')
token=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((root/'project-live-rows.json').read_text())
fixes={5763:'Bygg vid en kust på eget, neutralt eller allierat territorium. Erövra stora landområden. Utöva territoriell kontroll. Bygg krigsskepp och forska fram teknologier.',5766:'Träna helare och mästarenheter samt forska fram läkningsteknologier.',5804:'Förstärk vagnslägret med en palissad av spetsiga stockar. Det ökar lägrets hälsa med 50 % och huggmotstånd med 5 samt gör att lägret kan träna stockmurbräckor.',5813:'Träna mästarenheter och lätta belägringsmaskiner.',5835:'Kejserliga hovet',5839:'Stora tornet',5841:'StoraTornet'}
out=[]
for n,target in fixes.items():
 r=rows[n-1]; rid=r['translation_id']; src=r['source_forms']; old=r['target_forms']
 g=s.get('https://rest.api.transifex.com/resource_translations/'+rid,timeout=45); g.raise_for_status(); d=g.json()['data']; a=d['attributes']; cur=a.get('strings') or {}
 if cur!=old: raise RuntimeError(f'Guard mismatch at row {n}: {cur!r} != {old!r}')
 new={**cur,'other':target}
 payload={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':new}}}
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+rid,json=payload,timeout=45); q.raise_for_status()
 v=s.get('https://rest.api.transifex.com/resource_translations/'+rid,timeout=45);v.raise_for_status(); va=v.json()['data']['attributes'];got=va.get('strings') or {}
 if got!=new: raise RuntimeError(f'Readback mismatch row {n}: {got!r}')
 out.append({'order':n,'id':rid,'source_forms':src,'old_target_forms':old,'target_forms':new,'readback_forms':got,'reviewed_flag':va.get('reviewed')})
(root/'5751-5850-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('saved and GET-verified',len(out),'edits')
