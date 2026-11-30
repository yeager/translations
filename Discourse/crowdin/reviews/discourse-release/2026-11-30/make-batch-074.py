import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
143536:"Använd typografiregler för att göra texten lättare att läsa: byt ut raka citattecken ' mot typografiska citattecken ’, (tm) mot symbolen ™, -- mot tankstrecket –, med mera",
143538:'Grupper som kan visa råtexten för inlägg som har skapats via inkommande e-post. Det omfattar e-posthuvuden och annan teknisk information.',
143540:'Tillåter användare att koppla en utvald länk till sina ämnen. När inställningen är aktiverad visas länken tydligt intill ämnesrubriken i ämneslistor och kan redigeras av användare med tillräcklig behörighet. Länken kan göra ämnet lättare att förstå genom att ge tillgång till mer relaterat innehåll.',
143542:'Högsta tillåtna antal emojier i en ämnesrubrik. Om värdet är noll tillåts inga emojier i ämnesrubriker.',
143544:'Diakritiska tecken i sökfrågor ignoreras när den här inställningen är aktiverad. Då kan användare hitta resultat även om de inte skriver in rätt diakritiska tecken.',
143546:'Förhindra oneboxing av URL:er som leder till en sida som omdirigerar vidare. Då skapas inget visuellt förhandskort (onebox) för sådana URL:er, och URL:er som inte omdirigerar prioriteras.',
143548:'Ange det högsta antalet oneboxar som får ingå i ett enskilt inlägg. Oneboxar visar en förhandsvisning av länkat innehåll.',
143552:'Tillåt moderatorer att visa användarnas e-postadresser.',
143554:"Aktivera systemet för utmärkelser, en form av spelifiering som uppmuntrar positiva handlingar från användarna. Läs mer i <a href='https://meta.discourse.org/t/what-are-badges/32540' _target='blank'>Vad är utmärkelser?</a> på Discourse Meta.",
143556:'Anger det minsta antal tecken som användarnas lösenord måste innehålla på webbplatsen. Ett för lågt värde kan försämra säkerheten genom att göra lösenorden lättare att gissa för obehöriga. Ett för högt värde kan göra det svårare för användarna att komma ihåg sina lösenord.',
143558:'Ange minsta längd för administratörers lösenord. Det säkerställer att alla administratörslösenord uppfyller ett längdkrav som stärker säkerheten. Inställningen skyddar administratörskontot mot obehörig åtkomst.',
143560:'Det unika Client ID som din Google-applikation tillhandahåller för autentisering.',
143562:'Discord Client Secret Key används för autentisering och för att aktivera Discord-funktioner på webbplatsen, till exempel inloggning med Discord. Nyckeln hör till Discord-applikationen som skapats för webbplatsen och behövs för säker kommunikation med Discord API.',
143568:'Ange en samling profilbilder som användare kan välja mellan. Bilderna visas när en användare skapar sin profil eller byter profilbild.',
143570:'Aktivera den här inställningen för att ta bort extra information från bilder som laddas upp på webbplatsen, till exempel kameramodell, plats och datum då bilden togs. Det kan skydda användarnas integritet genom att hindra dem från att dela känslig information av misstag.',
143572:"Tillåter användare att omnämna varandra i inlägg med symbolen '@'.",
143574:'Den här inställningen styr den visuella layouten på sidan /categories på datorer. Du kan till exempel visa underkategorier med utvalda ämnen, de senaste ämnena eller populära ämnen. Layouten påverkar hur användarna utforskar och navigerar bland webbplatsens kategorier.',
143576:"Aktivera funktionen så att användare kan svara på ämnen direkt via e-post i stället för att logga in på webbplatsen. Mer information finns i <a href='https://meta.discourse.org/t/set-up-reply-by-email-with-pop3-polling/14003' target='_blank'>guiden på Meta</a>.",
143578:"Ange den högsta längden i byte för att ett e-postmeddelande ska klassas som 'kort' och få bilder borttagna. Om meddelandet inte överskrider gränsen tas bilder, till exempel avatarer och emojier, bort.",
143580:"Aktivera POP3-avläsning för att ta emot e-postsvar. Systemet kontrollerar då en angiven POP3-postlåda och hanterar inkommande e-post som svar i ämnen. Mer information finns i <a href='https://meta.discourse.org/t/set-up-reply-by-email-with-pop3-polling/14003' target='_blank'>guiden på Meta</a>.",
143582:'Antal minuter mellan kontroller av POP3-kontot efter nya meddelanden. OBS: Kräver omstart.',
143584:'Port för POP3-servern som ska kontrolleras efter e-post.',
143586:'Värdnamn för POP3-servern som ska kontrolleras efter e-post.',
143588:'Välj vilket e-posthuvud som ska användas för att identifiera skräppost. Alternativen är X-Spam-Flag, X-Spam-Status eller X-SES-Spam-Verdict. E-postmeddelandet markeras som skräppost utifrån huvudets värde. Om du till exempel väljer X-Spam-Flag klassas meddelanden med värdet YES i det huvudet som skräppost.',
143590:'Stänger av sammanfattningsmejl för alla användare på webbplatsen. Då slutar alla användare få mejl med populära ämnen och andra sammanfattningar av innehållet.',
143596:'Aktivera delning av anonymiserad användningsstatistik med CDCK, Inc. (”Discourse”). När inställningen är aktiverad samlas information om webbplatsens användning in och delas i anonymiserad form, så att inga personuppgifter röjs.',
143598:'Aktivera inbäddning av ämneslistor i HTML-format. Då kan listor från forumet enkelt bäddas in på andra webbplatser.',
143600:'Korta ned innehållet i inlägg som bäddas in från externa källor. När ett inlägg från en extern URL bäddas in på webbplatsen visas bara början av innehållet. Stäng av inställningen om hela inlägget ska visas.',
143602:'Ta bort utkast som inte har ändrats på mer än (n) dagar.',
143604:'Aktivera visning och användning av emojier i din Discourse-installation. Om inställningen är avstängd renderas inga emojier, och användarna kan inte komma åt eller använda dem i textfält.',
}
src=json.load(open(B/'batch-074-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={143536:["(tm)",'--','–','’','™'],143546:['(onebox)'],143572:["'@'"],143574:['/categories'],143554:['https://meta.discourse.org/t/what-are-badges/32540'],143576:['https://meta.discourse.org/t/set-up-reply-by-email-with-pop3-polling/14003'],143580:['https://meta.discourse.org/t/set-up-reply-by-email-with-pop3-polling/14003'],143588:['X-Spam-Flag','X-Spam-Status','X-SES-Spam-Verdict','YES'],143596:['CDCK, Inc.','(”Discourse”)'],143602:['(n)']}
errors=[]
for sid,r in byid.items():
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 text=targets[sid];e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));po.append(e);pot.append(ep);forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
 for tag in re.findall(r'<[^>]+>',r['text']):
  if tag not in text:errors.append({'id':sid,'missingMarkup':tag})
 for url in re.findall(r'https?://[^\s\'"<>]+',r['text']):
  if url not in text:errors.append({'id':sid,'missingURL':url})
 for token in re.findall(r'%\{[^}]+\}',r['text']):
  if len(re.findall(re.escape(token),r['text']))!=len(re.findall(re.escape(token),text)):errors.append({'id':sid,'placeholderMismatch':token})
 for token in protected.get(sid,[]):
  if token not in text:errors.append({'id':sid,'missingLiteral':token})
 if re.search(r'(.)\1\1',text,re.I):errors.append({'id':sid,'error':'triple identical letters'})
(B/'batch-074-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-074-reviewed.po'));pot.save(str(B/'batch-074-source.pot'));(B/'batch-074-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem];(B/'batch-074-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
(B/'batch-074-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlTagsAndUrlsCompared':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
