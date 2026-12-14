import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[160:200]
fixes={
'Bookmarklet':({'other':'Bokmärkeslänk'},'En svensk IT-term för en JavaScript-länk som sparas som bokmärke är ”bokmärkeslänk”; ”bokmärkesprogram” betecknar något annat.'),
'Read progress':({'other':'Inläsningsförlopp'},'I importvyn avser detta hur långt inläsningen av filen har kommit, inte läsning som aktivitet.'),
'Start scan':({'other':'Starta genomsökningen'},'I lösenordsgranskningen syftar scan på att genomsöka valvets uppgifter.'),
'Missing users? Only users that have vaults are shown.':({'other':'Saknar du någon användare? Endast användare som har ett valv visas.'},'Källan visas vid användarsökningen; frågan blir idiomatisk svenska och uttrycker att listan filtreras till användare med valv.'),
'Total time spent encrypting':({'other':'Total krypteringstid'},'En kort och naturlig svensk etikett för den sammanlagda tiden som krypteringen tar.'),
'Read':({'other':'Läsbehörighet'},'Occurrences visar en behörighetskolumn med kryssrutor; ”Read” anger läsbehörighet, inte att markera något som läst.'),
'Write':({'other':'Skrivbehörighet'},'Samma behörighetstabell som ”Read”; termen gör skrivbehörighet tydlig och parallell.'),
'Pending':({'other':'Inväntar svar'},'Källkoden visar detta som status för en användare med en väntande delningsinbjudan; statusen preciseras på svenska.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, occurrences, PHP-kommentarer och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':5,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-005-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
