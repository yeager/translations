import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-android-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Nextcloud/nextcloud-passman-android-sv-20261030.json'));prior_ids={x['string_id'] for x in prior};rows=[r for r in live if r['source_id'].rsplit(':',1)[-1] not in prior_ids][60:90]
fixes={
'Credential icon':({'other':'Ikon för inloggningsuppgift'},'Källan avser en inloggningsuppgift i singular; rättar den felaktiga pluralformen.'),
'Clear clipboard (after seconds)':({'other':'Töm urklipp efter (sekunder)'},'En naturlig svensk inställningsetikett med tidsenheten tydligt angiven.'),
'Vault auto-lock (after minutes)':({'other':'Lås valvet automatiskt efter (minuter)'},'Gör åtgärd och tidsenhet tydliga i en inställningsetikett.'),
'Hide app content in recents, screenshots and on non-secure displays':({'other':'Dölj appens innehåll i vyn Senaste, på skärmbilder och på osäkra skärmar'},'Återger alla tre skyddssituationerna; den tidigare svenska nämnde enbart skärmbilder.'),
'Vault will be locked in %1$d second':({'one':'Valvet låses om %1$d sekund','other':'Valvet låses om %1$d sekunder'},'Bevarar den indexerade formateringsplatshållaren och ger korrekta svenska singular- och pluralformer.'),
'The active vault has been automatically locked due to inactivity.':({'other':'Det aktiva valvet låstes automatiskt på grund av inaktivitet.'},'Återför den utelämnade orsaken till att valvet låstes.'),
'Vault Security':({'other':'Valvsäkerhet'},'Behåller att aviseringskanalen gäller säkerheten för valv.'),
'Enable password generator app shortcut':({'other':'Aktivera appgenvägen till lösenordsgeneratorn'},'Android app shortcut är en genväg i appstartaren, inte ett tangentbordskommando.'),
'Require every character type':({'other':'Kräv att alla teckentyper används'},'Gör kravet för lösenordsgeneratorn entydigt.'),
}
result=[]
for row in rows:
 source=row['source'];key=source.get('one',source['other']);target,rationale=fixes.get(key,(row['target'],'Radgranskad mot källtext, nyckel och Passman-Android-gränssnitt. Befintlig svenska är korrekt; källans tekniska innebörd bevaras.'))
 assert set(target)==set(source);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source'].get('one',r['source']['other']) for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman Android','resource':'passman-android','resource_id':'o:nextcloud:p:nextcloud:r:passman-android','review_date':'2026-12-14','batch_number':3,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-android-reviewed-batch-003-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; forms',out['form_count'],'corrections',sum(r['review_decision']=='correct' for r in result))
