import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-live-joined.json'));rows=live[80:120]
fixes={
'Are you sure you want to leave? This will corrupt this credential':({'other':'Är du säker på att du vill lämna sidan? Då kan inloggningsuppgiften skadas.'},'Källan avser en credential i singular och beskriver följden av att lämna. Måltexten får rätt numerus och tydligt orsakssamband.'),
'Credential unshared':({'other':'Inloggningsuppgiften delas inte längre'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
'Credential shared':({'other':'Inloggningsuppgiften har delats'},'Källsträngen står i singular; måltexten rättas från plural till singular.'),
'Toggle visibility':({'other':'Visa eller dölj'},'I fältkontrollens sammanhang är detta en knapp som visar eller döljer värdet; ”Växla synlighet” är onödigt tekniskt.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, occurrences och Passman-kontext. Befintlig svenska är korrekt och platshållare/grammatik bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman','resource':'passman','resource_id':'o:nextcloud:p:nextcloud:r:passman','review_date':'2026-12-14','batch_number':3,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-reviewed-batch-003-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
