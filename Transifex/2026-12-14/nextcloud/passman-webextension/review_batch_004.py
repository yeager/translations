import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][120:160]
fixes={
'Disable page':({'other':'Inaktivera för sidan'},'”För sidan” uttrycker att funktionen stängs av för den aktuella sidan.'),
'Disable site':({'other':'Inaktivera för webbplatsen'},'Samordnas med den närliggande sidinställningen och uttrycker webbplatsspecifik avstängning.'),
'Invalid server URL':({'other':'Ogiltig serveradress'},'Använder idiomatisk svensk term och samordnas med Passman Android.'),
'Empty master key!':({'other':'Huvudnyckeln är tom!'},'En fullständig svensk feltext är tydligare än den engelska nominalfrasens ordagranna översättning.'),
'Period':({'other':'Tidsintervall'},'I OTP-konfigurationen avser period tiden mellan engångskoderna; tidsintervall är tydligare på svenska.'),
'When the Password picker is unable to find any credentials, it will go to:':({'other':'När lösenordsväljaren inte hittar några inloggningsuppgifter går den till:'},'Inställningen väljer vilken vy lösenordsväljaren öppnar; ”går till” återger navigationen, inte en visning.'),
'You can reset your password. This will reset the extension to its default state.':({'other':'Du kan återställa lösenordet. Då återställs tillägget till standardläget.'},'Delar upp två handlingar så att det framgår att lösenordet och tillägget återställs var för sig.'),
"You don't have the permission to edit this credential.":({'other':'Du har inte behörighet att redigera den här inloggningsuppgiften.'},'Bevarar singularformen och källans avslutande punkt.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':4,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-004-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
