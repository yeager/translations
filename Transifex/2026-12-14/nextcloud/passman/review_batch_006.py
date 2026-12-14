import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[200:240]
fixes={
'Share until date':({'other':'Dela till och med'},'Källkoden placerar etiketten före ett datumfält; ”Dela till och med” bildar en naturlig svensk instruktion tillsammans med datumet.'),
'Click "Share" first':({'other':'Klicka först på ”Dela”'},'Svensk ordföljd och svenska typografiska citattecken gör knapphänvisningen idiomatisk.'),
'100/hour':({'other':'100 gissningar/timme'},'Detta är en hastighet för lösenordsgissningar i zxcvbn-modellen; enheten gör värdet begripligt.'),
'Throttled online attack':({'other':'Hastighetsbegränsad onlineattack'},'”Throttled” syftar här på begränsad gissningshastighet, inte på en allmänt begränsad nätattack.'),
'10/second':({'other':'10 gissningar/sekund'},'Detta är en hastighet för lösenordsgissningar; enheten gör värdet begripligt.'),
'Unthrottled online attack':({'other':'Onlineattack utan hastighetsbegränsning'},'”Unthrottled” syftar på gissningar utan hastighetsbegränsning.'),
'10k/second':({'other':'10 000 gissningar/sekund'},'Skriver ut k som svensk tusentalsgruppering och förklarar att värdet gäller lösenordsgissningar.'),
'10B/second':({'other':'10 miljarder gissningar/sekund'},'B står för billion i källan; svensk storleksordning uttrycks som miljarder och enheten anges.'),
'Pattern':({'other':'Mönster'},'I lösenordsanalysens detaljvy är detta mönstret som matchade; ”mönstermätning” ändrar betydelsen.'),
'Edit credential':({'other':'Redigera inloggningsuppgiften'},'Källan avser en credential i singular; måltexten rättas till singular och den etablerade Passman-termen.'),
'Create new credential':({'other':'Skapa en ny inloggningsuppgift'},'Källan avser en credential i singular; måltexten rättas till singular och en idiomatisk svensk fras.'),
'Share credential {{credential}}':({'other':'Dela inloggningsuppgiften {{credential}}'},'Källan avser en credential i singular; den dubblerade sammansättningen tas bort och platshållaren bevaras.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, occurrences, PHP-kommentarer och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':6,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-006-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
