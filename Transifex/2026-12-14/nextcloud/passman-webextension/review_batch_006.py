import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][200:240]
fixes={
'example.com':({'other':'exempel.se'},'Använder den användargodkända svenska exempeladressen i platshållaren.'),
'Force enable':({'other':'Tvinga till aktivering'},'Idiomatisk svensk formulering för att tvinga inställningen till aktiverat läge.'),
'Force disable':({'other':'Tvinga till inaktivering'},'Idiomatisk svensk formulering för att tvinga inställningen till inaktiverat läge.'),
'Enable email as username fallback filling (and vice versa)':({'other':'Använd e-postadress som reserv för användarnamn vid autofyll och tvärtom'},'Förtydligar att reservsubstitutionen sker vid automatisk ifyllning.'),
'Enable user event based form detection':({'other':'Aktivera formuläridentifiering baserad på användarhändelser'},'Svensk ordföljd gör klart att det är formuläridentifieringen som baseras på händelser.'),
'Basically useful for SPAs (but not necessarily)':({'other':'Främst användbart för ensidesapplikationer (SPA), men inte bara sådana'},'Använder full term tillsammans med vedertagen förkortning och fullbordar den svenska meningen.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':6,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-006-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
