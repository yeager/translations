import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][360:400]
fixes={
'Enable collecting new and updated passwords with the doorhanger overlay':({'other':'Aktivera frågerutan för att spara nya och uppdaterade lösenord'},'Översätter webbläsartilläggets doorhanger till den tydliga svenska benämningen frågeruta.'),
'Doorhanger':({'other':'Frågeruta'},'Använder samma tydliga svenska term som i inställningen.'),
'Card floats in a corner. Top row is a full-width banner along the top of the page.':({'other':'Kortet visas i ett av sidans hörn. Toppfältet är en banderoll som sträcker sig över hela sidans bredd.'},'Undviker den engelska bildliga användningen av ”floats” och beskriver placeringen konkret.'),
'Minimum console log level for this extension. Lower levels include more detail. The default for production is error.':({'other':'Lägsta loggnivå i konsolen för tillägget. Lägre nivåer innehåller fler detaljer. Standardnivån i produktionsmiljö är ”Fel”.'},'Markerar ”Fel” som loggnivå så det inte kan läsas som ett värde som är felaktigt.'),
'Diagnose and repair credentials left on the wrong vault key after an interrupted vault password change, or with a shared-credential key mismatch. This tool never uploads anything until you explicitly start a repair.':({'other':'Diagnostisera och reparera inloggningsuppgifter som fortfarande använder fel valvnyckel efter ett avbrutet lösenordsbyte, eller vars nyckel inte stämmer med nyckeln för en delad inloggningsuppgift. Verktyget laddar inte upp något förrän du uttryckligen startar en reparation.'},'Gör orsakerna till nyckelproblemet tydligare och bevarar den uttryckliga säkerhetsförsäkran.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':10,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-010-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
