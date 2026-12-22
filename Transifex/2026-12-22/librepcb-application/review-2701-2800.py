import csv, json, time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'))
block=rows[2700:2800]
assert len(block)==100
changes={
 2719:('Rita polygon i schemat','Translate the schematic drawing command idiomatically; “schematisk polygon” is an unnatural literal compound.'),
 2723:("Det gick inte att använda det angivna nätnamnet eftersom '%1' inte är ett giltigt nätnamn.",'“Angivet nätnamn” is natural Swedish and consistent with the adjacent message about the forced net.'),
 2751:('Automatiskt','This is the Auto checkbox for letter and line spacing, so use the Swedish adverb.'),
 2763:('Det gick inte att läsa in symbolerna','Use the standard Swedish UI verb for loading symbols.'),
 2765:('Det gick inte att läsa in symbolen','Use the standard Swedish UI verb for loading a symbol.'),
 2766:('Ogiltigt val','Use the established exact project term for “Invalid Selection”.'),
 2797:('Spegelvändning:','Translate the property label as the noun naming the mirrored state; preserve its colon.'),
}
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1]; url='https://rest.api.transifex.com/resource_translations/'+r['target_id']
 q=s.get(url,timeout=60); q.raise_for_status(); actual=q.json()['data']['attributes'].get('strings',{})
 if actual!=r['target_forms']: raise SystemExit(f'Preflight mismatch row {n}: live={actual!r}, snapshot={r["target_forms"]!r}')
 pre.append((n,r,actual,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{**old,'other':new}}}},timeout=60)
 if not q.ok: raise SystemExit(f'PATCH failed row {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60); q.raise_for_status(); actual=q.json()['data']['attributes'].get('strings',{})
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':{**old,'other':new},'actual':actual,'match':actual=={**old,'other':new},'reason':reason})
if not all(x['match'] for x in readback): raise SystemExit('API readback mismatch')
(D/'corrections-batch-2701-2800-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2701-2800-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
rb={x['row']:x for x in readback}
with (D/'line-review-2701-2800.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,2701):
  z=rb.get(n); target=z['actual'] if z else r['target_forms']
  note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.'
  change=f"{r['target_forms']} => {target}" if z else ''
  w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),change,note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
