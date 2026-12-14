import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-android-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Nextcloud/nextcloud-passman-android-sv-20261030.json'));prior_ids={x['string_id'] for x in prior};rows=[r for r in live if r['source_id'].rsplit(':',1)[-1] not in prior_ids][30:60]
fixes={'Are you sure you want to delete this credential?':({'other':'Är du säker på att du vill ta bort den här inloggningsuppgiften?'},'Källan avser en credential i singular; rättar den felaktiga pluralformen till singular.')}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, nyckel och Passman-Android-gränssnitt. Befintlig svenska är korrekt; källans tekniska innebörd bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman Android','resource':'passman-android','resource_id':'o:nextcloud:p:nextcloud:r:passman-android','review_date':'2026-12-14','batch_number':2,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-android-reviewed-batch-002-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
