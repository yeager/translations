import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[280:320]
fixes={
'Last accessed':({'other':'Senast använd'},'Listan visar när ett valv senast användes; ”öppnad” beskriver felaktigt att valvet skulle ha öppnats som en fil.'),
'No vaults found, why not create one?':({'other':'Hittade inga valv. Skapa ett?'},'Kort och idiomatisk svensk uppmaning i vyn som listar valv.'),
'Repeat vault password':({'other':'Upprepa valvlösenordet'},'Bestämd form passar fältetiketten för lösenordet som ska bekräftas.'),
'Your sharing keys will have a strength of 1024 bit, which you can change in "Settings" later.':({'other':'Dina delningsnycklar får styrkan 1 024 bitar. Du kan ändra den senare under ”Inställningar”.'},'Svensk tusentalsgruppering och enheten bitar; delar upp en lång mening och använder svenska typografiska citattecken.'),
'Go back to vaults':({'other':'Gå tillbaka till valvlistan'},'Avser återgång till vyn med listan över valv; ”till valv” blir ofullständigt på svenska.'),
'If you want this vault to be removed you can request that here.':({'other':'Om du vill ta bort valvet kan du begära det här.'},'Kortare, aktiv och naturlig svenska utan att ändra innebörden.'),
'After an admin destroys this vault, all credentials in it will be lost':({'other':'När en administratör raderar valvet går alla inloggningsuppgifter i det förlorade.'},'Korrigerar ordföljd och uttrycker konsekvensen idiomatiskt; radering är begripligare än att ”förstöra” ett valv.'),
'Request vault destruction':({'other':'Begär att valvet tas bort'},'Användarvänlig formulering för en begäran om radering.'),
'Yes, request an admin to destroy this vault':({'other':'Ja, be en administratör ta bort valvet'},'Klar svensk instruktion och konsekvent terminologi för borttagning.'),
'Cancel destruction request':({'other':'Återkalla begäran om borttagning'},'”Återkalla” är idiomatiskt för att dra tillbaka en begäran; borttagning används konsekvent.'),
'Vault destruction requested':({'other':'Begäran om borttagning av valvet har skickats'},'Statusmeddelandet anger tydligt att en begäran skickats.'),
'Request removed':({'other':'Begäran har tagits bort'},'Fullständig och idiomatisk statusfras.'),
'Destruction request pending':({'other':'Begäran om borttagning väntar på behandling'},'Uttrycker tydligt att begäran ännu behandlas.'),
'Warning! Adding credentials over HTTP is insecure!':({'other':'Varning! Det är osäkert att lägga till inloggningsuppgifter via HTTP!'},'Tar bort dubblerad orddel och gör varningen idiomatisk.'),
'Good Strength':({'other':'Starka'},'Navigationsfiltret gäller uppgifter med starka lösenord; adjektivformen samordnas med följande styrkekategorier.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, nyckel, användningsplats och Passman-sammanhang. Befintlig svenska är korrekt; platshållare och grammatisk funktion bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':8,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-008-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
