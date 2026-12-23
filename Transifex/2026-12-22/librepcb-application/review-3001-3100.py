import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[3000:3100]
assert len(block)==100
changes={
3001:('Borrdiameter för viahål','Use the established Swedish PCB term viahål and a natural noun relation.'),
3003:('Sparar det angivna värdet som standard i kortets konstruktionsregler','Remove the redundant compound standardvärde and improve the UI sentence.'),
3005:('Sparar det angivna värdet som standard för den aktuella nätklassen','Remove the redundant compound standardvärde.'),
3006:('Viahålets ytterdiameter','Use the established Swedish PCB term and natural genitive.'),
3009:('(inget värde angivet)','Use idiomatic Swedish for a field with no assigned value.'),
3010:('Skriv för att lägga till ett nytt attribut…','Use a Swedish ellipsis and natural instruction wording.'),
3013:('Tomma scheman','Preserve the plural meaning of the source label.'),
3022:('Välj önskad enhet (som anger vilket paket som ska användas).','Avoid the false friend “definierar” and use the established package terminology.'),
3023:('Välj önskad variant av landmönstret om det finns flera.','Use concise Swedish PCB terminology for a footprint variant.'),
3024:('Bekräfta med knappen och placera enheten med pekaren.','Use the Swedish UI term pekare and avoid the unnecessary adverb.'),
3029:('Oplacerade: %1','Use plural agreement for the counted unplaced items.'),
3045:('Det här bibliotekselementet innehåller allvarliga fel. Granska dem i panelen för regelkontroll.','Use natural Swedish UI wording.'),
3046:('Arbetsytan innehåller inga lokala bibliotek. Skapa först ett lokalt bibliotek i bibliotekshanteraren om du vill kunna välja ett.','Make the instruction concise and idiomatic.'),
3055:('Kopiera alla färger till urklipp','Use Swedish capitalization in the UI label.'),
3060:('Det gick inte att läsa in komponenten','Use the standard Swedish UI verb for loading a component.'),
3075:('Visa namnet på det nät som eventuellt är anslutet till stiftet när det läggs till i ett schema.','Clarify the parenthetical “if any” naturally.'),
3081:('Komponentens VÄRDE när den läggs till i schemat.','Make the label description grammatical while preserving the emphasized VALUE.'),
3087:('Om detta är markerat utlöses ett ERC-fel om signalen lämnas oansluten i schemat.','Use the natural Swedish equivalent of an error being raised.'),
3091:('Granska och korrigera signallistan vid behov. Ofta behövs inga ändringar, så fortsätt i så fall bara.','Replace the awkward parenthetical and improve readability.'),
3093:('Signallistan ska beskriva komponentens *elektriska* gränssnitt, inte de *mekaniska* lödöarna.','Remove the redundant definite phrase while preserving the contrast and markup.'),
3094:('Om en IC till exempel har minst två internt anslutna GND-lödöar ska du bara lägga till en GND-signal här.','Make the condition and instruction read naturally.'),
3095:('När komponenten är färdig går det inte längre att lägga till eller ta bort signaler.','Use natural Swedish word order.'),
}
# Confirm row IDs, snapshots, and no prior review of this contiguous block.
for n in range(3001,3101):
 reviewed_ids={parts[1] for f in D.glob('line-review-*.tsv') if f.name!='line-review-3001-3100.tsv' for line in f.read_text(encoding='utf-8').splitlines()[1:] if len(parts:=line.split('\t'))>1}
for n in changes:
 assert rows[n-1]['id'] not in reviewed_ids, f'row {n} has already been reviewed; do not duplicate work'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)).strip(chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1];url='https://rest.api.transifex.com/resource_translations/'+r['target_id']
 q=s.get(url,timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{})
 if actual!=r['target_forms']:raise SystemExit(f'Preflight mismatch row {n}: live={actual!r}, snapshot={r["target_forms"]!r}')
 pre.append((n,r,actual,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{**old,'other':new}}}},timeout=60)
 if not q.ok:raise SystemExit(f'PATCH failed row {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{})
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':{**old,'other':new},'actual':actual,'match':actual=={**old,'other':new},'reason':reason})
if not all(x['match'] for x in readback):raise SystemExit('API readback mismatch')
(D/'corrections-batch-3001-3100-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\\n')
(D/'corrections-batch-3001-3100-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\\n')
rb={x['row']:x for x in readback}
with (D/'line-review-3001-3100.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,3001):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.'
  change=f"{r['target_forms']} => {target}" if z else ''
  w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),change,note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
