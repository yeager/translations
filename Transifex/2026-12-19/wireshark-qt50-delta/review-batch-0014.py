import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0014-current.json').read_text())
fixes={
651:'Medelvärde för spridning (ms)',
652:'Max. spridning (ms)',
660:'Fält för visningsfilter',
662:'Visningsfilteruttryck …',
668:'Använd ett filter vid inläsning %1',
671:'Ogiltigt filter: ',
673:'Spara det här filtret',
674:'Ta bort det här filtret',
676:'Inställningar för filterknappar …',
677:'Fält för visningsfilter',
679:'Spara det här filtret',
680:'Ta bort det här filtret',
682:'Inställningar för filterknappar …',
683:'Använd ett visningsfilter %1 <%2/>',
684:'Visningsfilteruttryck …',
686:'Dialogruta',
687:'Välj ett fält för att börja skapa ett visningsfilter.',
689:'<html><head/><body><p>Sök i listan över fältnamn.</p></body></html>',
691:'<html><head/><body><p>Relationer kan användas för att begränsa fält till vissa värden. Varje relation fungerar så här:</p><table border="0" style=" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px;" cellspacing="2" cellpadding="0"><tr><td><p align="center"><span style=" font-weight:600;">finns</span></p></td><td><p>Matcha alla paket som innehåller det här fältet</p></td></tr><tr><td><p align="center"><span style=" font-weight:600;">==, != osv.</span></p></td><td><p>Jämför fältet med ett visst värde.</p></td></tr><tr><td><p align="center"><span style=" font-weight:600;">innehåller, matchar</span></p></td><td><p>Kontrollera om fältet innehåller en sträng eller matchar ett reguljärt uttryck.</p></td></tr><tr><td><p align="center"><span style=" font-weight:600;">ingår i</span></p></td><td><p>Jämför fältet med en viss uppsättning värden.</p></td></tr></table></body></html>\n\n',
693:'Som standard är jämförelser med ordningsoperatorer och relationerna innehåller, matchar och ingår i sanna om minst ett värde matchar. Kvantifieraren ”alla” tillämpar testet på samtliga värden i en ram.',
695:'Någon',
697:'Matcha mot det här värdet.',
699:'Om det finns en känd uppsättning giltiga värden för det valda fältet visas de här.',
}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/';review=[];writes=0
for row in rows:
 sid=row['resource_string_id'];tid=row['translation_id'];q=s.get(base+'resource_strings/'+sid,timeout=45);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']:raise RuntimeError(f'Source changed: {sid}')
 before=row['target'];wanted={'other':fixes[row['order']]} if row['order'] in fixes else before
 if wanted!=before:
  x=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);x.raise_for_status();writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f'Readback mismatch row {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0014-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
