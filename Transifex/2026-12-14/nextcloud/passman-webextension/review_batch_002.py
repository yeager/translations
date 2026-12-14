import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][40:80]
fixes={
'Detected changed password for user':({'other':'Ändrat lösenord upptäckt för användaren'},'Skriver statusmeddelandet idiomatiskt utan att lägga till en obelagd aktör.'),
'Website credential filter options':({'other':'Alternativ för matchning av inloggningsuppgifter på webbplatser'},'Förklarar att inställningarna gäller hur inloggningsuppgifter matchas mot webbplatser.'),
'You are using HTTP! Login credentials will be send in plain text. Your Passman credentials are still encrypted.':({'other':'Du använder HTTP! Inloggningsuppgifterna skickas i klartext. Dina inloggningsuppgifter i Passman är fortfarande krypterade.'},'Rättar den oidiomatiska sammansättningen Passman-data och anger exakt vilka uppgifter som fortfarande krypteras.'),
'Enable password picker overlay for selecting passwords / filling forms':({'other':'Visa lösenordsväljaren ovanpå webbsidan för att välja lösenord eller fylla i formulär'},'Återger överlägget idiomatiskt och ersätter snedstrecket med ett svenskt eller.'),
'When a password is found, go to list rather than last active tab':({'other':'Gå till listan i stället för den senast aktiva fliken när en inloggningsuppgift hittas'},'”Gå till listan” återger navigationen tydligare än ”visa listan”.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':2,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-002-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
