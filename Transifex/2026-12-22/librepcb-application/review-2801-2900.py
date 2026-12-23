import csv,json,time
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'));block=rows[2800:2900]
assert len(block)==100
html876=rows[2875]['target_forms']['other']
for old,new in [
('API-slutpunkter används för att komma åt onlinetjänster, till exempel för att ladda ner bibliotek från Internet.','API-slutpunkter används för att komma åt onlinetjänster, till exempel för att hämta bibliotek från internet.'),
('Du kan lägga till vilken server som helst till denna lista som implementerar LibrePCB API.','Du kan lägga till valfri server som implementerar LibrePCB-API:et i listan.'),
('För att helt inaktivera internetåtkomst, ta bara bort alla poster.','Ta bort alla poster om du vill inaktivera internetåtkomsten helt.'),
]:
 if old not in html876: raise SystemExit('HTML source segment missing: '+old)
 html876=html876.replace(old,new,1)
html878=rows[2877]['target_forms']['other']
for old,new in [
('Detta kan generera många API-anrop','Detta kan leda till många API-anrop'),
('Om funktionen är avstängd','Om funktionen är inaktiverad'),
('och ingen aktuell information visas utan att användaren uttryckligen begär det.','och ingen aktuell information visas om inte användaren uttryckligen begär det.'),
]:
 if old not in html878: raise SystemExit('HTML source segment missing: '+old)
 html878=html878.replace(old,new,1)
changes={
2804:('Symbol','LibrePCB documentation defines a gate as the symbol representing a component in the schematic; “port” is misleading here.'),
2805:("Symbol '%1'",'Use the same terminology as the adjacent Gate property; LibrePCB defines gates as the symbols representing component sections.'),
2810:("Det finns redan en komponent med namnet '%1' i schemat. Vill du byta plats på deras namn?",'Make the name swap explicit and idiomatic Swedish.'),
2813:('Egenskaper för stift','Use a clear Swedish phrase instead of a compressed compound.'),
2811:('Namnet används redan','Use natural Swedish definite form and preserve source punctuation.'),
2866:('Kretskort:','Use the Swedish term instead of the awkward plural acronym form “PCB:er”.'),
2875:('Internetåtkomst','Use established Swedish terminology and lowercase “internet” in compounds.'),
2876:(html876,'Fix the dangling relative clause and use idiomatic Swedish while preserving all HTML and URL markup.'),
2878:(html878,'Make the HTML help text idiomatic; preserve all tags and paragraph structure.'),
2883:('Klicka här för att lägga till en språkvariant','Translate locale as a language/region variant in this UI.'),
2892:('Ingen','Use the glossary-backed Swedish selection for “None” in the grid style selector.'),
2893:('Punkter','Use the reviewed grid-style term from the terminology database.'),
2900:("Är du säker på att du vill återställa alla inställningar till standardvärdena?\n\nObservera: Ändringen börjar gälla omedelbart och kan inte ångras!",'Use idiomatic Swedish and preserve the warning and paragraph break.'),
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
(D/'corrections-batch-2801-2900-proposed.json').write_text(json.dumps([{**x,'new':x['expected']} for x in readback],ensure_ascii=False,indent=2)+'\n')
(D/'corrections-batch-2801-2900-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
rb={x['row']:x for x in readback}
with (D/'line-review-2801-2900.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','string_id','context','source_forms_json','target_forms_after_review_json','change','review_note','api_readback'])
 for n,r in enumerate(block,2801):
  z=rb.get(n);target=z['actual'] if z else r['target_forms'];note=z['reason'] if z else 'Reviewed every source and target form, Swedish usage, context, punctuation, and markup; no correction needed.'
  change=f"{r['target_forms']} => {target}" if z else ''
  w.writerow([n,r['id'],r.get('context',''),json.dumps(r['source_forms'],ensure_ascii=False),json.dumps(target,ensure_ascii=False),change,note,'verified' if z else 'no change'])
print(f'Reviewed {len(block)} rows; submitted and read back {len(readback)} corrections.')
