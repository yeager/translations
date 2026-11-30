import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
150591:'Låt användare ange ett eget statusmeddelande (emoji + beskrivning).',
150603:'Läs in kategoriinformation efter hand, bara för användare i dessa grupper. Det förbättrar prestandan på webbplatser med många kategorier.',
150605:'Skapa ett viskningsinlägg när ett ämnes kategori eller taggar ändras. Funktionen kräver att viskningsinlägg är aktiverade.',
150631:"Logga utförliga diagnostikuppgifter om Google OAuth2 i <a href='%{base_path}/logs' target='_blank'>/logs</a>",
150663:"Regler för syntaxmarkering som ska ingå. (Varning: alltför många språk kan påverka prestandan.) Se <a href='https://highlightjs.org/demo/' target='_blank'>https://highlightjs.org/demo</a> för en demonstration",
150849:'Dölj användarens offentliga profil som standard.',
150851:'Inaktivera närvarofunktioner som standard.',
151041:'Medlemmar med högre förtroendenivå som har visat engagemang genom att läsa och som nu kan använda fler funktioner. Alla medlemmar i gruppen är också medlemmar i gruppen trust_level_0.',
151197:'Det går inte att ta bort en eller flera användare. De kan vara administratörer, ha för många inlägg eller ha ett alltför gammalt inlägg.',
151199:'borttagen i en massradering',
151271:'Utmärkelsen Regelbunden delas ut när du når förtroendenivå 3. Tack för att du har varit en aktiv del av vår gemenskap i flera månader. Du är nu en av våra mest aktiva läsare och en pålitlig bidragsgivare som gör vår gemenskap bättre. Nu kan du kategorisera om och byta namn på ämnen, använda kraftfullare flaggor för skräppost och få många fler gillningar per dag.',
151303:'Visa hjälptext för e-postfältet i registreringsformuläret.',
151305:'Visa hjälptext för användarnamnsfältet i registreringsformuläret.',
151307:'Visa hjälptext för fältet för fullständigt namn i registreringsformuläret.',
151309:'Visa hjälptext för lösenordsfältet i registreringsformuläret.',
151467:'När en användare får en utmärkelse för ett visst inlägg visas den i inläggets rubrik.',
151469:"Ange i robots.txt att sökmotorer får indexera webbplatsen. Du kan <a href='%{base_path}/admin/customize/robots'>åsidosätta robots.txt här.</a> <b>VARNING</b>: Felaktiga regler kan hindra sökmotorer från att genomsöka webbplatsen som avsett.",
151501:'Lösenord',
151627:'Du kan bara bjuda in personer till personliga meddelanden.',
151629:'Tyvärr tillåter den användaren inte att du skickar personliga meddelanden.',
151631:'Tyvärr tillåter du inte att den användaren skickar personliga meddelanden till dig.',
151633:'Antal gånger moderatorer har fått personliga meddelanden med ytterligare uppgifter i anmälan.',
151635:'Antal gånger användare har fått ett personligt meddelande via anmälningsdialogen.',
151639:"""Begränsar åtkomsten till ALLA uppladdningar (bilder, video, ljud, text, PDF-filer, ZIP-filer med mera). Om ”Inloggning krävs” är aktiverat kan bara inloggade användare komma åt uppladdningarna. Annars begränsas åtkomsten bara till medieuppladdningar i personliga meddelanden och privata kategorier. VARNING: Den här inställningen är komplex och kräver djupa administrativa kunskaper. Läs mer i <a target="_blank" href="https://meta.discourse.org/t/-/140017">ämnet om säkra uppladdningar på Meta</a>.""",
151641:'Ta automatiskt bort taggar som inte används i några ämnen eller personliga meddelanden.',
151643:'%{username} skickade ett personligt meddelande till dig i "%{topic}" - %{site_title}',
151727:'Nya konton kan bara registreras via Discourse Connect.',
153501:'Ange om fältet för fullständigt namn i registreringsformuläret ska vara obligatoriskt, valfritt eller dolt.',
153579:'Dölj privata ämnen och personliga meddelanden för administratörer i vissa delar av gränssnittet. Innehållet är fortfarande synligt på andra ställen. Det här är ingen säkerhetsfunktion: administratörer har alltid åtkomst till allt innehåll på webbplatsen.',
153653:'Den här inställningen styr hur sidan /categories visas på mobila enheter.'}
src=json.load(open(B/'batch-077-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
retained={151501:'Lösenord'};corrected={151643:{'oldTranslationId':2314865,'oldText':'%{username} skickade dig ett privat meddelande i "%{topic}" - %{site_title}','text':targets[151643]}}
forms=[];po=polib.POFile();pot=polib.POFile();meta={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};po.metadata=meta;pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={150631:['%{base_path}','/logs','Google OAuth2'],150663:['https://highlightjs.org/demo/'],151041:['trust_level_0'],151469:['%{base_path}','robots.txt'],151639:['ALLA','VARNING','https://meta.discourse.org/t/-/140017','target="_blank"','href="https://meta.discourse.org/t/-/140017"'],151643:['%{username}','%{topic}','%{site_title}',' - %{site_title}'],151727:['Discourse Connect'],153653:['/categories']}
errors=[]
for sid,r in byid.items():
 text=targets[sid]; existing=r.get('translations',[]); retain=False; correction=None
 if sid in retained:
  if len(existing)!=1 or not existing[0].get('isPreTranslated') or existing[0].get('text')!=retained[sid]:errors.append({'id':sid,'error':'expected exact TM suggestion changed'})
  retain=True
 elif sid in corrected:
  c=corrected[sid]
  if len(existing)!=1 or existing[0].get('id')!=c['oldTranslationId'] or not existing[0].get('isPreTranslated') or existing[0].get('text')!=c['oldText']:errors.append({'id':sid,'error':'expected TM translation changed'})
  correction={'translationId':c['oldTranslationId'],'oldText':c['oldText'],'reason':'replace exact Crowdin TM suggestion whose “privat meddelande” conflicts with current project terminology “personligt meddelande”; word order improved'}
 elif existing:errors.append({'id':sid,'error':'unexpected existing translation'})
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text,**({'retainExisting':True} if retain else {}),**({'replaceExisting':correction} if correction else {})})
 po.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context','')));pot.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context','')))
 tags1=re.findall(r'<[^>]+>',r['text']);tags2=re.findall(r'<[^>]+>',text)
 if tags1!=tags2:errors.append({'id':sid,'error':'markup mismatch','source':tags1,'target':tags2})
 if r['text'].count('(')!=text.count('(') or r['text'].count(')')!=text.count(')'):errors.append({'id':sid,'error':'parenthesis mismatch'})
 for url in re.findall(r'https?://[^\s\'"<>]+',r['text']):
  if url not in text:errors.append({'id':sid,'missingURL':url})
 for token in set(re.findall(r'%\{[^}]+\}',r['text'])):
  if r['text'].count(token)!=text.count(token):errors.append({'id':sid,'placeholderMismatch':token})
 for token in protected.get(sid,[]):
  if token not in text:errors.append({'id':sid,'missingLiteral':token})
 lexical=re.sub(r'<[^>]+>|https?://[^\s\'"<>]+','',text)
 if re.search(r'(.)\1\1',lexical,re.I):errors.append({'id':sid,'error':'three identical letters'})
(B/'batch-077-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-077-reviewed.po'));pot.save(str(B/'batch-077-source.pot'));(B/'batch-077-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-077-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
(B/'batch-077-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlTagsAndUrlsCompared':True,'placeholdersCompared':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'retainedExactTM':sum(bool(x.get('retainExisting')) for x in forms),'correctedExactTM':sum(bool(x.get('replaceExisting')) for x in forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
