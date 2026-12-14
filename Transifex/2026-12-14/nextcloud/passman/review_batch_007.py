import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[240:280]
fixes={
'Beginning':({'other':'Hela tiden'},'Nyckeln i källkoden är alltime och etiketten gäller filtret för borttagna uppgifter; ”Hela tiden” uttrycker hela tidsintervallet.'),
'Showing {{number_filtered}} of {{credential_number}} credentials':({'other':'Visar {{number_filtered}} av {{credential_number}} inloggningsuppgifter'},'Tar bort en upprepad del av ordet och använder etablerad term för credential; båda platshållarna bevaras.'),
'Share':({'other':'Dela'},'Detta är en åtgärd i listan över valvets uppgifter; ”Resurs” är en felöversättning.'),
'If you want to put the credential in another vault,':({'other':'Om du vill lägga in inloggningsuppgiften i ett annat valv,'},'Rättar en tredubblad upprepning och använder singular eftersom källan avser en uppgift.'),
'Expiry time':({'other':'Förfallotid'},'”Förfallotid” är idiomatisk svenska för när en uppgift upphör att gälla.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, nyckel, användningsplats och Passman-sammanhang. Befintlig svenska är korrekt; platshållare och grammatisk funktion bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':7,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-007-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
