import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-android-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Nextcloud/nextcloud-passman-android-sv-20261030.json'));prior_ids={x['string_id'] for x in prior};rows=[r for r in live if r['source_id'].rsplit(':',1)[-1] not in prior_ids][:30]
fixes={
'Incorrect Nextcloud backend URL or unable to connect':({'other':'Felaktig Nextcloud-serveradress eller så gick det inte att ansluta'},'Tydliggör att det gäller serveradressen och skriver den tvåledade felorsaken på naturlig svenska.'),
'Text copied to clipboard':({'other':'Texten har kopierats till urklipp.'},'En fullständig och idiomatisk statusfras gör tydligt vad som kopierats.'),
'Last accessed:':({'other':'Senast använd:'},'”Åtkommen” är en onaturlig direktöversättning här; etiketten anger när uppgiften senast användes.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, nyckel och Passman-Android-gränssnitt. Befintlig svenska är korrekt; källans tekniska innebörd bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman Android','resource':'passman-android','resource_id':'o:nextcloud:p:nextcloud:r:passman-android','review_date':'2026-12-14','batch_number':1,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-android-reviewed-batch-001-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
