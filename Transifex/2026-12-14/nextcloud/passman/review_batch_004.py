import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[120:160]
fixes={
'Upload or enter your OTP secret':({'other':'Ladda upp eller ange din hemliga OTP-nyckel'},'”OTP secret” är den hemliga nyckel som används för engångskoder. Den svenska formuleringen är naturlig och konsekvent med etiketten ”Hemlig nyckel”.'),
'Digits':({'other':'Antal siffror'},'I OTP-inställningarna anger fältet antalet siffror i koden, inte en lista med siffror.'),
'Generate password on creation':({'other':'Generera lösenord när posten skapas'},'Tar bort upprepningen ”skapa … skapande” och gör tydligt att detta gäller när en post skapas.'),
'Require every character type':({'other':'Kräv minst ett tecken av varje typ'},'I lösenordsgeneratorn betyder inställningen att lösenordet måste innehålla minst ett tecken ur varje vald teckengrupp.'),
'Enter vault password to confirm export.':({'other':'Ange valvets lösenord för att bekräfta exporten.'},'Svenskan behöver bestämd/possessiv form här; ”valvets lösenord” är idiomatiskt.'),
'Total progress':({'other':'Totala framstegen'},'”Framsteg” används naturligt om hur långt en process har kommit; ”förlopp” betyder själva processen.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, occurrences och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':4,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-004-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
