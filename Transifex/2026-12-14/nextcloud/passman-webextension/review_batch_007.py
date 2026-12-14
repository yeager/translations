import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][240:280]
fixes={
'Enable form detection on URL changes, checked by interval (of 1s)':({'other':'Aktivera formuläridentifiering vid URL-ändringar genom kontroll varje sekund'},'Uttrycker aktiveringsinställningen och gör kontrollintervallet tydligt på svenska.'),
'In-memory (session / time limited)':({'other':'I minnet (begränsad till sessionen eller en viss tid)'},'Förklarar begränsningen utan den grammatiskt otympliga sammansättningen sessions- eller tidsbegränsad.'),
'Switch':({'other':'Byt'},'Knappen byter aktiv serveranslutning; ”Byt” är naturligare än ”Växla” här.'),
'Switched active server':({'other':'Den aktiva servern byttes'},'Naturligt och tydligt statusmeddelande efter ett lyckat serverbyte.'),
'Could not switch server':({'other':'Det gick inte att byta server'},'Använder idiomatiskt verb för att välja en annan sparad server.'),
'This rewrite is still under active development. Expect rough edges.$BR$Found a bug? Please open an issue on $LINK_START$GitHub$LINK_END$.':({'other':'Den här versionen är fortfarande under aktiv utveckling, så allt är inte helt polerat.$BR$Hittat ett fel? Öppna gärna ett ärende på $LINK_START$GitHub$LINK_END$.'},'Återger ”rough edges” med naturlig svenska och bevarar alla platshållare och den avsedda radbrytningen.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':7,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-007-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
