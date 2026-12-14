import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][400:440]
fixes={
'$OK_COUNT$ OK, $ACTIONABLE_COUNT$ can be repaired, $BROKEN_COUNT$ broken, $SKIPPED_COUNT$ skipped.':({'other':'$OK_COUNT$ felfria, $ACTIONABLE_COUNT$ kan repareras, $BROKEN_COUNT$ skadade och $SKIPPED_COUNT$ har inte kontrollerats.'},'Skriver om den uppräknade statusen till naturlig svenska och bevarar samtliga räknarplatshållare.'),
'Shared-key mismatch':({'other':'Nyckeln för den delade inloggningsuppgiften stämmer inte'},'Gör det tydligt vilken nyckel som inte stämmer i återställningsverktygets status.'),
'Skipped':({'other':'Ej kontrollerad'},'Återger utvecklarkommentaren: uppgiften har inte utvärderats, exempelvis om den är borttagen eller saknar kontrollerbara fält.'),
'Shared with you':({'other':'Delad med dig'},'Översätter den tidigare engelskspråkiga måltexten; kommentaren avser en uppgift som någon annan har delat med användaren.')}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':11,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-011-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
