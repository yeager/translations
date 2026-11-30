import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
145086:'Nya ämnen från användare som inte tillhör någon av dessa grupper måste godkännas. Ämnen som skapas av administratörer och moderatorer godkänns alltid.',
145088:'Inlägg som innehåller inbäddade medier och skapas av användare som inte tillhör någon av dessa grupper skickas till personalen för granskning. Inlägg från administratörer och moderatorer tillåts alltid.',
145090:'Användaren måste tillhöra en grupp för att kunna skapa användar-API-nycklar.<br>\n<b>VARNING</b>: Om du ändrar tillitsnivån kan användare med lägre tillitsnivå inte längre logga in via Discourse Hub.<br>\n Administratörer och moderatorer kan alltid skapa användar-API-nycklar.',
145094:'Grupper som får märka ämnen med taggar. Administratörer och moderatorer får alltid göra det.',
145116:"Klient-ID för LinkedIn-inloggning, registrerat på <a href='https://www.linkedin.com/developers/apps' target='_blank'>https://www.linkedin.com/developers/apps</a>",
145118:"Klienthemlighet för LinkedIn-inloggning, registrerad på <a href='https://www.linkedin.com/developers/apps' target='_blank'>https://www.linkedin.com/developers/apps</a>",
145122:'Låt användare i dessa grupper SKAPA personliga meddelanden. VIKTIGT: 1) Alla användare kan SVARA på meddelanden. 2) Administratörer och moderatorer kan SKAPA meddelanden till alla användare. 3) Grupper för tillitsnivåer omfattar även högre nivåer. Välj trust_level_1 om du vill tillåta TL1, TL2, TL3 och TL4, men inte TL0. 4) Gruppinställningar för interaktion åsidosätter den här inställningen när meddelanden skickas till specifika grupper.',
145410:'Låt CDCK, Inc. (Discourse) presentera den här gemenskapen på <a href=\'https://discover.discourse.org\' target=\'_blank\'>sidan Upptäck</a> och i Discourse marknadsföringsmaterial. Då delar du de uppgifter som krävs för att webbplatsen ska kunna ingå i tjänsten. Observera att Discourse avgör vilka gemenskaper som marknadsförs.',
145592:'Ange om sidofältet eller rubrikens rullgardinsmeny ska vara webbplatsens huvudmeny. Sidofältet rekommenderas.',
146532:'Placering av knappen i sidofältet som växlar till chatten',
146578:"Ytterligare tillåtna skriptkällor. Den aktuella värden och CDN ingår som standard. Läs mer i <a href='https://meta.discourse.org/t/mitigate-xss-attacks-with-content-security-policy/104243' target='_blank'>Begränsa XSS-attacker med Content Security Policy.</a> (CSP). Källor för andra värdar ignoreras eftersom strict-dynamic är aktiverat.",
146580:"Värdet måste vara antingen 'unsafe-eval' eller 'wasm-unsafe-eval', eller ha formatet '<hash algorithm>-<base64 value>' där hash-algoritmen är sha256, sha384 eller sha512. Se till att värdet omges av enkla citattecken.",
146608:'Antal dagar som sammanställda poster över webhook-händelser ska sparas.',
146824:'Ta bort användarens kopplade konto när användaren byter lösenord.',
146949:'En koppling mellan en GitHub-organisation eller användare och en GitHub-åtkomsttoken. Token används för att skapa Onebox-förhandsvisningar av privata GitHub-kodförråd, incheckningar, pull-begäranden, ärenden och filinnehåll. Utan detta visas förhandsvisningar bara för offentliga GitHub-URL:er.',
147171:'Låt användare i dessa grupper göra sina egna inlägg till wikiinlägg. Administratörer och moderatorer får alltid göra sina egna inlägg till wikiinlägg.',
149411:"Iframe-URL:er måste börja med http:// eller https:// och innehålla minst ett ytterligare '/'",
149491:'Antal dagar innan tomma ämnesstubbar som slagits ihop tas bort automatiskt. Ange -1 om de aldrig ska tas bort. Ange 0 om de ska tas bort direkt.',
149527:'Visa ämneskartan längst ned i ämnet när det har minst 10 svar.',
149529:'Visa ämneskartan även om ämnet saknar svar.',
149739:'Ange vilka standardåtgärder i inläggsmenyn som ska visas och i vilken ordning. Ytterligare åtgärder som lagts till av insticksmoduler eller teman hanteras separat och visas inte i listan.',
149741:'Åtgärder i inläggsmenyn som ska döljas som standard och bara visas när man klickar på knappen med tre punkter. Ytterligare åtgärder som lagts till av insticksmoduler eller teman hanteras separat och visas inte i listan.',
150057:"Så här hanteras vidarebefordrade mejl till Discourse. <a href='https://meta.discourse.org/t/-/62977' target='_blank'>Läs mer</a>",
150247:'Visa antal besökare globalt och i EU på sidan /about. Det kan ta några minuter innan statistiken visas när du har aktiverat inställningen.',
150457:'Aktivera smarta listor som standard när text skrivs i redigeraren.',
150523:'Alla nya användare måste godkännas av en moderator eller administratör innan de får logga in. (Obs! Om du aktiverar inställningen tas alternativet ”ämne att öppna efter inbjudan” bort.)',
150553:'avaktiverad|inaktiv|ej aktiverad',
150555:'avaktiverad|inaktiv|ej aktiverad',
150557:'sidofält|rubrikens rullgardinsmeny',
150587:'Konvertera automatiskt HTML till Markdown när text klistras in i redigeraren.'}
src=json.load(open(B/'batch-076-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();meta={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};po.metadata=meta;pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={145116:['LinkedIn','https://www.linkedin.com/developers/apps'],145118:['LinkedIn','https://www.linkedin.com/developers/apps'],145122:['trust_level_1','TL1','TL2','TL3','TL4','TL0'],145410:['CDCK, Inc.','Discourse','https://discover.discourse.org','target=\'_blank\''],146578:['https://meta.discourse.org/t/mitigate-xss-attacks-with-content-security-policy/104243','CSP','strict-dynamic'],146580:["'unsafe-eval'","'wasm-unsafe-eval'","'<hash algorithm>-<base64 value>'",'sha256','sha384','sha512'],146824:['kopplade konto'],146949:['GitHub','GitHub-URL:er'],149411:['http://','https://'],149739:['insticksmoduler'],149741:['insticksmoduler'],150057:['https://meta.discourse.org/t/-/62977'],150247:['/about'],150553:['|'],150555:['|'],150557:['|']}
errors=[]
for sid,r in byid.items():
 text=targets[sid]
 if r.get('translations'):errors.append({'id':sid,'error':'unexpected existing target'});continue
 e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));po.append(e);pot.append(ep)
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
 src_tags=re.findall(r'<[^>]+>',r['text']);dst_tags=re.findall(r'<[^>]+>',text)
 if src_tags!=dst_tags:errors.append({'id':sid,'markup':{'source':src_tags,'target':dst_tags}})
 for url in re.findall(r'https?://[^\s\'"<>]+',r['text']):
  if url not in text:errors.append({'id':sid,'missingURL':url})
 for token in re.findall(r'%\{[^}]+\}',r['text']):
  if r['text'].count(token)!=text.count(token):errors.append({'id':sid,'placeholder':token})
 for token in protected.get(sid,[]):
  if token not in text:errors.append({'id':sid,'missingProtectedLiteral':token})
 if (r['identifier'].startswith('site_settings.keywords.') and r['text'].count('|')!=text.count('|')):errors.append({'id':sid,'error':'keyword separators changed'})
 lexical=re.sub(r'<[^>]+>|https?://[^\s\'"<>]+','',text)
 if re.search(r'(.)\1\1',lexical,re.I):errors.append({'id':sid,'error':'three identical letters'})
po.save(str(B/'batch-076-reviewed.po'));pot.save(str(B/'batch-076-source.pot'))
(B/'batch-076-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');(B/'batch-076-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-076-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
(B/'batch-076-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlTagsAndUrlsCompared':True,'pipeDelimitersChecked':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
