import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-android-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Nextcloud/nextcloud-passman-android-sv-20261030.json'));prior_ids={x['string_id'] for x in prior};rows=[r for r in live if r['source_id'].rsplit(':',1)[-1] not in prior_ids][90:]
fixes={
'Error parsing QR code':({'other':'Det gick inte att läsa av QR-koden'},'En användarvänlig formulering för fel när appen avkodar en QR-kod.'),
'No matching credentials or auto-fillable fields were found':({'other':'Inga matchande inloggningsuppgifter eller fält som kan autofyllas hittades'},'Använder konsekvent termen inloggningsuppgifter och uttrycker autofyllningsfunktionen naturligt.'),
'No active vault. Cannot add credential!':({'other':'Inget aktivt valv. Det går inte att lägga till en inloggningsuppgift!'},'Källan avser en inloggningsuppgift i singular; ersätter även den inkonsekventa termen autentiseringsuppgifter.'),
'Manual credential search as autofill fallback option':({'other':'Manuell sökning efter inloggningsuppgifter som reservmetod för autofyll'},'Gör funktionen begriplig på svenska och använder konsekvent terminologi.'),
'Set as autofill service':({'other':'Ställ in som autofylltjänst'},'”Ställ in” beskriver hur appen väljs som Androids autofylltjänst; ”ange” betyder att mata in ett värde.'),
'Enable case-insensitive credential sort':({'other':'Aktivera sortering av inloggningsuppgifter utan hänsyn till skiftläge'},'Förtydligar att inställningen sorterar inloggningsuppgifter, inte själva etiketterna.'),
'Credential list sort settings':({'other':'Inställningar för sortering av inloggningsuppgifter'},'Återger att detta är inställningar för hur uppgifterna sorteras.'),
'Restore custom credential sort order':({'other':'Återställ den anpassade sorteringsordningen för inloggningsuppgifter'},'Återställer vilket innehåll sorteringsordningen gäller.'),
}
result=[]
for row in rows:
 source=row['source'];key=source.get('one',source['other']);target,rationale=fixes.get(key,(row['target'],'Radgranskad mot källtext, nyckel och Passman-Android-gränssnitt. Befintlig svenska är korrekt; källans tekniska innebörd bevaras.'))
 assert set(target)==set(source);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source'].get('one',r['source']['other']) for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman Android','resource':'passman-android','resource_id':'o:nextcloud:p:nextcloud:r:passman-android','review_date':'2026-12-14','batch_number':4,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-android-reviewed-batch-004-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
