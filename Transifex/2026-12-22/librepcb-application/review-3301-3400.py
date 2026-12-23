import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[3300:3400];assert len(block)==100
changes={
3302:('Importera %1 bibliotek','Keep the count placeholder separate from the noun; it is not a compound modifier.'),
3311:('Markera om biblioteket inte längre ska användas.','Remove the repeated demonstrative and use natural Swedish.'),
3334:('Kopiera bibliotekselement till ett annat bibliotek och behåll alla UUID:n, till exempel för att åsidosätta ett skrivskyddat element','Use natural Swedish and the established colon form for UUID in the plural.'),
3340:('Vill du verkligen ta bort %1?','Use the natural Swedish confirmation question.'),
3356:('Stäng det öppna paketet','Remove the awkward literal “currently opened”.'),
3358:('Kasta alla ändringar och läs in det öppna paketet från disken igen','Use natural UI wording for reloading.'),
3379:('Hämta ett befintligt bibliotek manuellt från internet','Use Swedish capitalization and the established download verb.'),
3384:('Dela upp det aktuella fönstret i ytterligare en del','Use natural word order.'),
}
reviewed_ids={parts[1] for f in D.glob('line-review-*.tsv') if f.name!='line-review-3301-3400.tsv' for line in f.read_text(encoding='utf-8').splitlines()[1:] if len(parts:=line.split('\t'))>1}
for n in changes: assert rows[n-1]['id'] not in reviewed_ids,f'row {n} already reviewed'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)).strip(chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1];url='https://rest.api.transifex.com/resource_translations/'+r['target_id'];q=s.get(url,timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{})
 if actual!=r['target_forms']:raise SystemExit(f'Preflight mismatch row {n}: live={actual!r}, snapshot={r["target_forms"]!r}')
 pre.append((n,r,actual,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{**old,'other':new}}}},timeout=60)
 if not q.ok:raise SystemExit(f'PATCH failed row {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{});readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':{**old,'other':new},'actual':actual,'match':actual=={**old,'other':new},'reason':reason})
if not all(x['match'] for x in readback):raise SystemExit('API readback mismatch')
(D/'corrections-batch-3301-3400-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n');(D/'corrections-batch-3301-3400-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n');rb={x['row']:x for x in readback}
with (D/'line-review-3301-3400.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL);w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,3301):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.';w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),f"{r['target_forms']} => {target}" if z else '',note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
