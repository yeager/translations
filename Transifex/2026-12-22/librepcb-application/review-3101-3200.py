import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[3100:3200]
assert len(block)==100
changes={
3103:('Varianter och logikportar','Use Swedish conjunction and established component-gate terminology.'),
3104:('Ange namnen på komponentens elektriska signaler i tabellen nedan. Ofta kan du behålla namnen från symbolens stift.','Use natural Swedish instructions and clarify the relation to symbol pins.'),
3105:('I det här steget får stiften inte vara oanslutna eller sammankopplade, det vill säga ha dubbla signalnamn. Du kan ändra detta på följande sidor.','Clarify the constraint and replace the awkward literal “rework”.'),
3110:('Varianten saknar logikport!','Use the established term for component gates.'),
3111:('Lägg till logikportar i komponenten genom att välja motsvarande symboler.','Use consistent and unambiguous terminology.'),
3112:('De flesta komponenter består av en enda logikport. En fyrkanalig ADC kan till exempel byggas upp av fyra logikportar med en kanal vardera.','Improve readability and make the channel relationship explicit.'),
3113:('Logikportarna ingår alla i samma komponent men kan placeras var för sig i scheman.','Preserve plural schematics and express the relationship naturally.'),
3118:('THT (alla anslutningsben)','Translate leads with the Swedish electronics term.'),
3119:('SMT (alla anslutningsben)','Translate leads with the Swedish electronics term.'),
3120:('THT+SMT (blandade anslutningsben)','Translate leads with the Swedish electronics term.'),
3122:('Ingen (utesluts från BOM/PnP)','Use singular agreement for the “None” option.'),
3138:('Om du vill importera KiCad- eller Eagle-bibliotek skapar du ett nytt bibliotek, till exempel ”KiCad-import” eller ”Eagle-import”. Öppna sedan biblioteket och starta importguiden via Arkiv → Importera.','Rewrite the source-faithful but unidiomatic instruction and standardize Swedish quotation and menu-path typography.'),
3145:('Markera om bibliotekselementet inte längre bör användas.','Remove the repeated demonstrative and use natural Swedish.'),
3149:('Ange eventuellt specifika artikelnummer för enheten. De kan sedan användas för att skapa en stycklista (BOM) från projektet.','Replace the false friend “konkreta” and improve the referent.'),
3164:('Återställ alla lödöar till läget ”oansluten”.','Preserve the displayed state value and use Swedish quotation marks.'),
3166:('Skriv för att filtrera signaler...','Preserve the three-dot ellipsis used in the source.'),
3167:('Paketet innehåller inga lödöar, så stifttilldelningen är tom.','Use the established Swedish package term consistently.'),
3185:('Hämta bibliotek','Use the established Swedish verb for downloading.'),
3187:('Hämta och installera ett bibliotek via webbadress','Use Swedish URL terminology and a natural action label.'),
3191:('Fyll polygonen med konturfärgen (endast när den är sluten)','Remove the redundant possessive pronoun.'),
3192:('Greppyta','Use a concise Swedish label for the area where the footprint can be grabbed.'),
3193:('Tillåt att komponentavtrycket flyttas genom att klicka inom polygonens område','Clarify what “grabbing” means in this UI context.'),
}
# Do not alter supplemental rows already reviewed.
reviewed_ids={parts[1] for f in D.glob('line-review-*.tsv') if f.name!='line-review-3101-3200.tsv' for line in f.read_text(encoding='utf-8').splitlines()[1:] if len(parts:=line.split('\t'))>1}
for n in changes: assert rows[n-1]['id'] not in reviewed_ids,f'row {n} already reviewed'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip(chr(34)).strip(chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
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
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{})
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':{**old,'other':new},'actual':actual,'match':actual=={**old,'other':new},'reason':reason})
if not all(x['match'] for x in readback):raise SystemExit('API readback mismatch')
(D/'corrections-batch-3101-3200-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-3101-3200-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
rb={x['row']:x for x in readback}
with (D/'line-review-3101-3200.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL);w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,3101):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.'
  prior=n in {3133,3183,3188}
  w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),f"{r['target_forms']} => {target}" if z else '',note,'verified' if z else 'no change; previously reviewed' if prior else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
