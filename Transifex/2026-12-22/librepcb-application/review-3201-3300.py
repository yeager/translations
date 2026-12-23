import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[3200:3300];assert len(block)==100
changes={
3204:('Lödmasköppningar','Use the PCB context: exposures are openings in the solder mask, not generic exposures.'),
3212:('Greppyta','Use the established translation from the adjacent footprint toolbar.'),
3213:('Tillåt att symbolen flyttas genom att klicka inom polygonens område','Clarify the meaning of grabbing in this UI.'),
3217:('Fyll polygonen med konturfärgen (endast när den är sluten)','Use the reviewed identical source string from the footprint toolbar.'),
3218:('Viahålets ytterdiameter','Use the established Swedish PCB term viahål.'),
3220:('Visa en cirkel runt pekaren med det aktuella nätets kopparavstånd när du ritar','Use the Swedish UI term pekare and improve word order.'),
3223:('Sparar det angivna värdet som standard i kretskortets konstruktionsregler','Remove the redundant compound standardvärde.'),
3225:('Sparar det angivna värdet som standard för den aktuella nätklassen','Remove the redundant compound standardvärde.'),
3226:('Borrdiameter för viahål','Use the established Swedish PCB term and natural noun relation.'),
3234:('Det här bibliotekselementet har duplicerats. Vill du markera det som utfasat?','Use the reviewed demonstrative style and check the full status question.'),
3238:('Filerna har ändrats på disken. Stäng och öppna fliken igen för att se ändringarna.','Replace the awkward passive recommendation with a direct Swedish instruction.'),
3241:('Kasta eventuella ändringar och läs in filerna från disken igen','Use natural Swedish UI wording.'),
3245:('Lager på kortets ovansida','Clarify which side of the board is meant.'),
3246:('Lager på kortets undersida','Clarify which side of the board is meant.'),
3247:('Lager på kortets ovan- och undersida','Make the board-side reference explicit and concise.'),
3249:('Dölj alla','Use the standard Swedish UI verb and match other visibility actions.'),
3252:('Centrera','Use the established Swedish alignment command.'),
3254:('Elektrisk regelkontroll','Use concise Swedish technical terminology.'),
3258:('Kontroll av paketkategori','Use the established package terminology consistently.'),
3264:('Snabbåtkomst','Use the standard Swedish compound spelling.'),
3266:('Stöd LibrePCB-projektet med en donation så att utvecklingen och underhållet kan fortsätta – tack!','Use Swedish punctuation spacing and the Swedish dash glyph.'),
3270:('Användarhandbok och introduktionsguide','Replace the awkward compound “kom igång-guide” with natural Swedish.'),
3282:('Vissa bibliotek som markerats för avinstallation kan inte installeras just nu. Därför går det inte att ångra borttagningen.','Clarify the irreversible deletion warning in natural Swedish.'),
3284:('Verkställ','Use the Swedish UI term for applying pending operations.'),
3292:('Inga externa komponentbibliotek är installerade. Välj bibliotek att hämta från internet för att få tillgång till komponenter som motstånd, lysdioder och mikrokontroller.','Use the accurate Swedish electronics term for library parts.'),
3293:('Det finns inga lokala bibliotek i arbetsytan. Om du vill skapa egna bibliotekselement lägger du först till ett lokalt bibliotek med knappen ovan.','Use natural word order and the UI’s library-element terminology.'),
}
reviewed_ids={parts[1] for f in D.glob('line-review-*.tsv') if f.name!='line-review-3201-3300.tsv' for line in f.read_text(encoding='utf-8').splitlines()[1:] if len(parts:=line.split('\t'))>1}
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
(D/'corrections-batch-3201-3300-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n');(D/'corrections-batch-3201-3300-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n');rb={x['row']:x for x in readback}
with (D/'line-review-3201-3300.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL);w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,3201):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.';w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),f"{r['target_forms']} => {target}" if z else '',note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
