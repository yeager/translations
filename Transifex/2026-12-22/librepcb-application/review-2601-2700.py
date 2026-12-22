import json,csv,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8')); block=rows[2600:2700]
assert len(block)==100
# The long HTML string is revised by UI context and preserves every tag, placeholder and paragraph.
html_old=rows[2646]['target_forms']['other']
html_new=html_old
repls=[
('Denna dialogruta låter dig uppdatera alla projektbibliotekselement till den senaste versionen som finns i arbetsytans bibliotek.','I den här dialogrutan kan du uppdatera alla projektbibliotekselement till den senaste versionen i arbetsytans bibliotek.'),
('Så om du modifierade några bibliotekselement i arbetsytan, tillämpar denna uppdatering dessa ändringar även på projektet.','Om du har ändrat bibliotekselement i arbetsytan överför uppdateraren även ändringarna till projektet.'),
('> Observera att denna uppdateringsfunktion för närvarande är mycket begränsad: </span>','>Observera: Uppdateraren har för närvarande mycket begränsad funktionalitet:</span>'),
('> - Projektet måste stängas under uppdateringsprocessen (projektet kommer att stängas automatiskt).</span>','>  - Projektet måste vara stängt medan det uppdateras (det stängs automatiskt).</span>'),
('> - Partiella uppdateringar är inte möjliga. Antingen kommer alla eller inga bibliotekselement att uppdateras.</span>','>  - Det går inte att uppdatera delar av biblioteket. Antingen uppdateras alla bibliotekselement eller inga.</span>'),
('> - Brytande ändringar i bibliotekselement kan göra att uppdateringen misslyckas (dvs inga element kommer att uppdateras).</span>','>  - Ändringar i bibliotekselement som bryter bakåtkompatibiliteten kan göra att uppdateringen misslyckas (då uppdateras inga element).</span>'),
('> - Uppdateringen kan inte ångras. Det rekommenderas att först skapa en säkerhetskopia av projektet!</span>','>  - Det går inte att ångra uppdateringen. Skapa därför en säkerhetskopia av projektet först!</span>')]
for old,new in repls:
 if old not in html_new: raise SystemExit('HTML source segment not found: '+old[:100])
 html_new=html_new.replace(old,new,1)
changes={
2601:('Tekniker:','Plural label for the THT/SMT/Mixed options.'),
2628:('Nytt blad','Align with the adjacent “Blad %1” and exact Swedish project TM.'),
2633:('Kretskort %1','Use the same Swedish term as the full confirmation message and nearby pick/place UI.'),
2635:('Kopiera kretskort','Use consistent Swedish board terminology in ProjectEditor.'),
2636:('Lägg till nytt kretskort','Use consistent Swedish board terminology and correct adjective agreement.'),
2638:('Ta bort kretskort','Use consistent Swedish board terminology in ProjectEditor.'),
2640:('Formulär','Use the Swedish noun and exact project terminology.'),
2647:(html_new,'Rewrite the HTML help text idiomatically while preserving all markup and source line breaks.'),
2657:('[LYCKADES] Alla bibliotekselement har uppdaterats.','Use idiomatic Swedish for a success log status and preserve the source’s bracketed label.'),
2673:('Ange namn...','Use a natural Swedish input hint.'),
}
# Preflight all proposed corrections against the live API before writing any.
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
pre=[]
for n,(new,reason) in changes.items():
 r=rows[n-1];url='https://rest.api.transifex.com/resource_translations/'+r['target_id']
 q=s.get(url,timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 if actual!=r['target_forms'].get('other',''):raise SystemExit(f'Preflight mismatch row {n}: {actual!r}')
 pre.append((n,r,actual,new,reason))
for n,r,old,new,reason in pre:
 q=s.patch('https://rest.api.transifex.com/resource_translations/'+r['target_id'],json={'data':{'id':r['target_id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}},timeout=60)
 if not q.ok:raise SystemExit(f'PATCH failed at {n}: {q.status_code} {q.text[:500]}')
 time.sleep(.15)
readback=[]
for n,r,old,new,reason in pre:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+r['target_id'],timeout=60);q.raise_for_status();actual=q.json()['data']['attributes'].get('strings',{}).get('other','')
 readback.append({'row':n,'id':r['id'],'target_id':r['target_id'],'old':old,'expected':new,'actual':actual,'match':actual==new,'reason':reason})
if not all(x['match'] for x in readback):raise SystemExit('API readback mismatch')
(D/'corrections-batch-2601-2700-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2601-2700-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
rb={x['row']:x for x in readback}
with (D/'line-review-2601-2700.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,2601):
  source=r['source_forms']; target=r['target_forms']; z=rb.get(n)
  if z:target={'other':z['actual']}; note=z['reason']; change=f"{z['old']} => {z['actual']}"
  else:note='Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.';change=''
  w.writerow([n,r['id'],r.get('context',''),json.dumps(source,ensure_ascii=False),json.dumps(target,ensure_ascii=False),change,note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows and all plural forms; submitted/read back {len(readback)} corrections.')
