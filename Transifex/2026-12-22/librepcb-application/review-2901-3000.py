import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[2900:3000]
assert len(block)==100
changes={
2901:('Förkasta ändringar?','Use the exact established LibrePCB TM and termbank translation.'),
2902:('Du har ändrat vissa inställningar som går förlorade när du stänger dialogrutan. Vill du verkligen förkasta ändringarna?','Use idiomatic Swedish and the established discard terminology.'),
2907:('Återställ alla meddelanden som du permanent har dolt (t.ex. med alternativet ”visa inte igen”) så att de visas på nytt.','Explain the dismissed-message setting naturally and consistently with the adjacent UI label.'),
2908:('Antal dolda meddelanden: %1.','Avoid forcing singular/plural agreement around a numeric placeholder.'),
2914:('Visa ett DRC-fel om det finns kopparobjekt (t.ex. spår eller viahål) i zonen. Endast kopparplan får fylla zonen utan att utlösa ett fel.','Use natural Swedish and established PCB vocabulary while preserving the DRC rule and punctuation.'),
2916:('Förhindra att kopparplan fyller zonen.','Use idiomatic Swedish for a zone-fill rule.'),
2918:('Visa ett DRC-fel om det finns en öppning i lödmasken som kan frilägga koppar i zonen.','Clarify the solder-mask rule in natural Swedish.'),
2919:('Ingen blottad koppar','Name the no-exposed-copper rule precisely.'),
2920:('Visa ett DRC-fel om det finns några placerade enheter i zonen.','Use natural Swedish word order.'),
2933:('Tolkar biblioteken...','Replace the anglicism with the Swedish verb for parsing/import interpretation.'),
2934:('Avbröts.','Use the established natural Swedish status phrasing.'),
2951:('Kretskortsdesign','Translate the desktop GenericName as a software category, not as a person.'),
2953:('Visa källkoden','Use the standard Swedish UI verb for this action.'),
2956:('(kopiera detta till felrapporter)','Remove the translated politeness marker and keep the compact parenthetical instruction.'),
2957:('Medverkande','Use the Swedish heading used for a software credits/contributors page.'),
2958:('LibrePCB bygger på insatser från många bidragsgivare och sponsorer samt på programvarukomponenter med öppen källkod och grafik.','Rewrite the direct translation in natural Swedish while preserving all four kinds of support.'),
2959:('Stort tack till alla som på ett eller annat sätt stöttar LibrePCB!','Use idiomatic Swedish.'),
2960:('Se %1 för en lista över aktuella sponsorer.','Use concise natural Swedish.'),
2963:('LibrePCB är ett fritt projekt med öppen källkod som drivs av %1 med stöd från många andra bidragsgivare.','Avoid the unnatural compound “gemenskapsprojekt” while preserving the community/project meaning.'),
2970:('Markera den här lödön för presspassning','Use established Swedish press-fit terminology and avoid a hybrid English compound.'),
2971:('Kortets sida','Translate the PCB surface side, not a short edge.'),
2976:('Ange text här...','Align the repeated input hint with the reviewed terminology.'),
2979:('Borrdiameter för viahål','Use a natural Swedish relation instead of a possessive.'),
2980:('Spegla','This is a mirror toggle/action, not a mirror object.'),
2984:('Markera den här lödön för presspassning','Use established Swedish press-fit terminology and avoid a hybrid English compound.'),
2991:('Ange text här...','Align the repeated input hint with the reviewed terminology.'),
2997:('Ange text här...','Align the repeated input hint with the reviewed terminology.'),
2994:('Stiftets namn','Use a natural Swedish phrase for the short property label.'),
2995:('Stiftets längd','Use a natural Swedish phrase for the short property label.'),
2999:('Ange text här...','Align the repeated input hint with the reviewed terminology.'),
}
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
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
(D/'corrections-batch-2901-3000-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2901-3000-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
rb={x['row']:x for x in readback}
with (D/'line-review-2901-3000.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,2901):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.'
  change=f"{r['target_forms']} => {target}" if z else ''
  w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),change,note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
