import json,requests
from pathlib import Path
D=Path(__file__).parent;BASE='https://rest.api.transifex.com/'
T=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};BH={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
rows=json.loads((D/'live-rows.json').read_text());targets=[r for r in rows if r['key']=='FactionName_africans' and r['source_forms'].get('other')=='africans']
assert len(targets)==2
for r in targets:
 x=requests.get(BASE+'resource_translations/'+r['translation_id'],headers=H,timeout=60);x.raise_for_status();cur=x.json()['data'];attrs=cur['attributes'];old=(attrs.get('strings') or {}).get('other')
 if attrs.get('reviewed') or old!='Afrikaner':raise RuntimeError(f'unexpected {old!r} reviewed={attrs.get("reviewed")}')
 patch={'data':[{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':'Afrikanska folk'}}}]}
 y=requests.patch(BASE+'resource_translations',headers=BH,json=patch,timeout=90);y.raise_for_status()
 z=requests.get(BASE+'resource_translations/'+r['translation_id'],headers=H,timeout=60);z.raise_for_status();actual=(z.json()['data']['attributes'].get('strings') or {}).get('other')
 if actual!='Afrikanska folk':raise RuntimeError(f'readback {actual!r}')
 r['target_forms']={'other':actual};r['translated']=True
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
props=json.loads((D/'proposal-ultrapack.json').read_text());props['FactionName_africans\tafricans']='Afrikanska folk';(D/'proposal-ultrapack.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n')
receipt=json.loads((D/'apply-ultrapack-receipt.json').read_text())
for x in receipt:
 if x['key']=='FactionName_africans' and x['source']=='africans':x['target']='Afrikanska folk'
(D/'apply-ultrapack-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
(D/'extra-review-receipt.json').write_text(json.dumps([{'translation_id':r['translation_id'],'resource':r['resource'],'key':r['key'],'source':'africans','old_target':'Afrikaner','target':'Afrikanska folk','readback_exact':True} for r in targets],ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'corrected':len(targets),'readback_exact':True,'target':'Afrikanska folk'},ensure_ascii=False))
