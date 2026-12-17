import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());review=[];changes=[]
fixes={
1452:('[font="sans-bold-18"]Integritetspolicy för 0\u00a0A.D. Empires Ascendant – flerspelarlobbyn[/font]','Translates the generic interface phrase “Multiplayer Lobby” and separates the product name clearly.'),
1457:('Ett unikt spelarnamn krävs för att få rankingpoäng. Det gör att spelare, moderatorer och utvecklare kan känna igen personer de har mött, kommunicera om spelet och samordna matcher. Det gör det också möjligt för moderatorer att upprätthålla användarvillkoren.','Repairs the run-on coordination, clarifies the purpose of unique names, and uses the established ranking-score term.'),
1458:('Spelarnamnet är en pseudonym. Wildfire Games känner inte till spelarnas verkliga identitet, såvida de inte själva lämnar ut personuppgifter, till exempel sitt riktiga namn, i lobbychatten, via andra tjänster från Wildfire Games eller offentligt. Identiteten kan också bli känd om IP-adressen används i en rättsprocess.','Rewrites the ungrammatical “känns inte till av”, clarifies identifiable information and makes the exception structure readable without changing the stated cases.'),
1461:('Wildfire Games lagrar bara en hash av lösenordet. Därför kan det lösenord som användaren valt inte röjas vid ett dataintrång.','Improves the causal clause and avoids implying that a hash itself is the password.'),
1463:('När en spelare står värd för en match i flerspelarlobbyn skickas spelarens IP-adress till alla som ansluter till matchen.','Removes redundant “spelare” and keeps the disclosed data flow explicit.'),
1464:('Wildfire Games lagrar spelarnas IP-adresser och kan utifrån dem härleda offentligt tillgängliga uppgifter om geografiskt läge och internetleverantör (till exempel från ”geolite2”) för att:','Clarifies what data is inferred and repairs the parenthetical example.'),
1465:(' 1. upprätthålla användarvillkoren när personer skapar flera konton utan Wildfire Games tillstånd, särskilt efter att de stängts av från tjänsten för brott mot användarvillkoren.','Matches the source’s single leading space and makes the numbered item a grammatical continuation of “för att”.'),
1466:('    IP-adresser sparas inte längre än tre år för detta ändamål.','Restores the source’s four-space list indentation.'),
1467:(' 2. göra det möjligt att väcka åtal vid cyberattacker (EU-domstolens pressmeddelande nr 112/16).','Makes the second purpose parallel with the first list item.'),
1468:('Wildfire Games använder inte IP-adressloggarna för något annat ändamål, i synnerhet inte för marknadsföring. Företaget lämnar inte heller ut IP-adresser till allmänheten eller tredje part och raderar IP-adresser som inte längre behövs för de angivna ändamålen.','Repairs the broken parallel construction and keeps all three source commitments explicit.'),
1469:('[font="sans-bold-14"]4. Närvaro på nätet[/font]','Replaces the English-derived compound with idiomatic Swedish.'),
1470:('Alla spelare som är inloggade får se vilka spelare som är anslutna till flerspelarlobbyn och vilka matcher de har gått med i.','Corrects tense (“joined”) and clarifies that this information is visible to all online players.'),
1473:('Wildfire Games lagrar offentliga chattmeddelanden och uppgifter om närvaro på nätet för följande ändamål:','Replaces “online-närvaro” and the awkward construction “uppfylla syften”.'),
1474:(' 1. Moderatorer kan granska chattmeddelanden för att upprätthålla användarvillkoren.','Matches source indentation exactly.'),
1478:('Spelare kan få rankingpoäng i flerspelarlobbyn. Poängen speglar deras skicklighet i spelet.','Uses the established ranking-score term and makes the sentence more direct.'),
1479:('Wildfire Games publicerar alla spelares rankingpoäng. Spelarna kan använda dem för att hitta matcher som passar deras önskemål om tävlingsnivå eller jämna lag.','Repairs the mistranslated “graderingen”, awkward “tillåter” and unclear matchmaking phrase while retaining both purposes.'),
1480:('Under en rankad match skickar spelarna uppgifter om spelet till Wildfire Games, till exempel antal tränade enheter, insamlade resurser och vem som vann matchen. Wildfire Games använder statistiken för att justera spelarnas rankingpoäng.','Uses the established terminology and natural Swedish list structure.'),
1482:(' 1. kontrollera att rankingpoängen är korrekta samt identifiera och beivra relaterade brott mot användarvillkoren.','Removes the redundant “betygspoäng”, aligns indentation and makes the list item grammatical.'),
1487:('[font="sans-bold-14"]Säkerhet vid behandling:[/font]','Uses the natural Swedish preposition for data processing.'),
1489:('Personuppgifter skyddas mot oavsiktlig förlust genom krypterade säkerhetskopior som bevaras under en ytterligare period (GDPR 30.1.g, GDPR 32).','Clarifies the otherwise incomplete “ytterligare tid” while retaining the source’s additional-retention meaning.'),
1490:('Alla personuppgifter som Wildfire Games behandlar samlas in från användaren (GDPR 14).','Uses the natural Swedish expression for data being obtained from the user.'),
1495:('3. Wildfire Games behandlar inga andra uppgifter för flerspelarlobbyn och begär inte samtycke till behandling av uppgifter (GDPR 6.1.a, GDPR 7, GDPR 8, GDPR 13.2.c).','Corrects the compound inflection and improves the legal-language wording.'),
1497:('1. Kontakta Wildfire Games genom att skicka e-post till webmaster snabel-a wildfiregames punkt com (GDPR 13.1.a, GDPR 13.1.b).','Replaces colloquial “mail” with standard Swedish “e-post”.'),
1498:('   Kontakta den här adressen om du vill utöva någon av dina rättigheter.','Turns the impersonal, stilted sentence into a clear instruction while preserving its reference to the contact above.'),
}
for i,r in enumerate(rows[1450:1500],1451):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare arbete i github/yeager/translations och svensk TM; grammatik, register, formatering och interpunktion kontrollerade.'
 if i in fixes:value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against old reviewed 0 A.D. lobby and ingame PO; significant prior policy defects are corrected here.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1451-1500.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1451,1500],'rows_reviewed':50,'previous_work_check':'Existing privacy-policy translations from github/yeager/translations compared row by row; identified and corrected substantial grammar and clarity defects.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1451-1500.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1451-1500-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1451-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
