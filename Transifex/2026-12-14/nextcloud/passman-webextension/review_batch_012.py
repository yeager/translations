import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][440:]
fixes={
'All selected credentials were repaired successfully.':({'other':'Alla valda inloggningsuppgifter har reparerats.'},'Använder naturlig svensk perfektform i bekräftelsen efter en lyckad åtgärd.'),
'Repaired successfully':({'other':'Reparationen lyckades'},'Gör statusmeddelandet till en fullständig, naturlig svensk fras.'),
'$SUCCEEDED$ repaired, $FAILED$ failed.':({'other':'$SUCCEEDED$ reparerades, $FAILED$ misslyckades.'},'Använder parallella verbformer för antalet lyckade respektive misslyckade reparationer.'),
'Your default vault password was updated to the preferred password.':({'other':'Valvets standardlösenord har ändrats till det valda lösenordet.'},'”Det valda lösenordet” är idiomatiskt och tydligt för användarens valda mål-/föredragna lösenord.'),
'Open vault recovery':({'other':'Öppna verktyget för valvåterställning'},'Förtydligar att detta är en knapp som öppnar verktyget.'),
'When enabled, credentials that already decrypt correctly are copied too, so the result is a complete, usable replacement rather than only the broken subset.':({'other':'När detta är aktiverat kopieras även inloggningsuppgifter som redan kan dekrypteras. Resultatet blir då en komplett och användbar ersättning i stället för enbart den skadade delen.'},'Fungerar för både nytt valv och JSON-export; källan begränsar inte ersättningen till ett valv.'),
'Working…':({'other':'Arbetar…'},'Tar bort det felaktiga mellanrummet före ellipstecknet i progressetiketten.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':12,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-012-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
