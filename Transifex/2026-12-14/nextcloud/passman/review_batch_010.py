import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[360:382]
fixes={
'Minimum vault key strength':({'other':'Minsta tillåtna styrka för valvnyckel'},'”Tillåtna” klargör att detta är en administrativ minimigräns för lösenordsstyrkan.'),
'Allow users on this server to share passwords with other users':({'other':'Tillåt användare på servern att dela lösenord med andra användare'},'”På servern” är den naturliga svenska formuleringen och samordnas med den närliggande inställningen.'),
'Move credentials from one account to another':({'other':'Flytta inloggningsuppgifter mellan konton'},'Tar bort dubbleringen och använder en kort, naturlig formulering för verktygets funktion.'),
'Source account':({'other':'Ursprungskonto'},'”Ursprungskonto” är den etablerade och idiomatiska motpolen till målkonto i en flyttfunktion.'),
'Destination account':({'other':'Målkonto'},'Kompakt och idiomatisk svensk term för kontot som tar emot uppgifterna.'),
'Requests to destroy vault':({'other':'Begäranden om borttagning av valv'},'Följer den användarvänliga termen borttagning som används i den tillhörande begärandefunktionen.'),
'Request ID':({'other':'ID för begäran'},'Gör tydligt att ID:t identifierar begäran, inte personen som begär.'),
'Requested by':({'other':'Begäran från'},'Naturlig tabellrubrik för den som skickat in begäran.'),
'Reason':({'other':'Orsak'},'”Orsak” är den idiomatiska termen i formulär för borttagningsbegäranden.'),
'Click here to request\n\t\t\t\t\tit':({'other':'Klicka här för att hämta den'},'Knappen hämtar och visar den delade inloggningsuppgiften; den singulara syftningen blir tydlig.'),
'Dismiss':({'other':'Stäng'},'I gränssnittet stänger knappen meddelandet; ”Avfärda” låter som om man avvisar ett erbjudande.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, nyckel, användningsplats och Passman-sammanhang. Befintlig svenska är korrekt; platshållare och grammatisk funktion bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':10,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-010-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
