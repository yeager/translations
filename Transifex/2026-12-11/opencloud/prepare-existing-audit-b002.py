import gzip,json,pathlib
D=pathlib.Path(__file__).parent;rows=json.load(gzip.open(D/'live-rows.json.gz','rt'))
files=['ios-review-proposal.json','small-resources-review-proposal.json','web-admin-review-proposal.json','web-pkg-review-proposal.json','web-contacts-review-proposal.json','web-files-review-proposal.json','web-pdf-viewer-review-proposal.json','new-strings-review-proposal.json','existing-corrections-proposal.json'];done=set()
for f in files:done.update(x.get('translation_id') for x in json.load(open(D/f)))
for batch in ['existing-audit-b001-review.json']:done.update(x['translation_id'] for x in json.load(open(D/batch)))
selected=[r for r in rows if r['translation_id'] not in done][:40];assert len(selected)==40;out=[]
changes={
'auth_connection_button':('Ansluter…','Statusmeddelande under anslutningen; svensk presensform återger pågående handling naturligt.'),
'auth_biometric_summary':('Aktivera ett kod- eller mönsterlås för att kunna använda det här alternativet.','Omskrivet för att undvika upprepningen av ”aktivera” och tydliggöra att kod- eller mönsterlås är ett krav.'),
'prefs_touches_with_other_visible_windows':'Tryck genom andra synliga fönster',
'prefs_subsection_security_summary':('Ställ in ett lås för appen och tillåt tryck genom andra synliga fönster.','Förtydligar att appen låses och att tryck tillåts genom överlagrade fönster.'),
'prefs_camera_picture_upload_conditions_summary':('Uppladdningar startas när alla valda villkor är uppfyllda.','Använder villkor i stället för alternativ, eftersom nyckeln och föregående inställning avser uppladdningsvillkor.')}
for r in selected:
 old=r['target_forms'].get('other') or '';new=old;comment='Radgranskad mot källtext, nyckel och OpenCloud Android-inställningar; befintlig översättning är korrekt och behålls.'
 change=changes.get(r['key'])
 if change:
  if isinstance(change,tuple):new,comment=change
  else:new=change;comment='Radgranskad mot källtext och inställningsfunktionen; förtydligar att tryck tillåts genom överlagrade fönster.'
 out.append({**r,'previous_target':old,'reviewed_target':new,'comment':comment,'action':'corrected' if new!=old else 'reviewed-unchanged'})
(D/'existing-audit-b002-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('selected',len(out),'corrections',sum(r['reviewed_target']!=r['previous_target'] for r in out))
