import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
143606:'Välj den emojiuppsättning du föredrar. Olika emojiuppsättningar kan ge emojierna på webbplatsen olika utseenden.',
143608:'Tillåter användning av reguljära uttryck för att filtrera ord. När funktionen är aktiverad grupperas känsliga ord efter skillnader mellan versaler och gemener. Alla valda ord sammanställs sedan till ett enda reguljärt uttryck, och ordgränser läggs till runt ord som bevakas som vanliga ord. Den här metoden för filtrering med reguljära uttryck ger mer kontroll över innehållsmodereringen genom stöd för avancerade ordmönster. Inställningen gör det också enkelt att ersätta ursprungstexten med en valfri ersättningstext.',
143612:'Styr standardfrekvensen för aviseringar om gillningar. Användare som inte har anpassat sina aviseringsinställningar följer den här standarden.',
143614:'Anger standardstorleken på texten på webbplatsen. Varje användare kan senare ändra storleken efter eget önskemål.',
143616:'Välj standardläge för räknaren som visas i sidtitlarna på webbplatsen. Det gäller alla sidor om det inte ändras separat.',
143618:"Aktivera taggar för ämnen? Läs mer i <a href='https://meta.discourse.org/t/admin-guide-to-tags-in-discourse/121041'>Administratörsguide om taggar på Meta</a>.",
143620:'Ange hur taggar ska visas på webbplatsen. Anpassa utseendet för en enhetlig layout som är lätt att använda.',
143626:'Visa en banner som ber användaren om tillåtelse att skicka pushaviseringar. Den visas bara om pushaviseringar inte redan är aktiverade, enheten stöder dem och användaren antingen har skrivit ett inlägg eller använder en Progressive Web App (PWA). Bannern visas inte igen om användaren redan har stängt den eller beviljat eller nekat behörighet.',
143628:'Aktivera pushaviseringar i datorgränssnittet. Funktionen visar aviseringar i realtid direkt på datorn och kan öka användarnas engagemang och hålla dem uppdaterade. Den är dock beroende av att webbläsaren stöder pushaviseringar.',
143630:'Ange namnet på Gravatar-tjänsteleverantören. Namnet används vanligtvis för att visa vilken källa som tillhandahåller Gravatar-bilder till webbplatsen.',
143632:'Ange URL:en till Gravatar-leverantörens API. Den behövs för att omvandla e-postadresser till Gravatar-URL:er där profilbilderna lagras.',
143636:'Infoga automatiskt det regelstridiga inlägget i e-postmallen när en användare tystas eller stängs av',
143908:'Visa länken ”Powered by Discourse” till discourse.org längst ned på de flesta sidor.',
144924:'Låt medlemmar i de valda grupperna förse alla personliga meddelanden med taggar',
145058:'Grupper som får skapa nya ämnen. Administratörer och moderatorer får alltid skapa ämnen.',
145060:'Grupper som får redigera inlägg som har markerats som wiki. Administratörer och moderatorer får alltid redigera wikiinlägg.',
145062:'Grupper som får redigera inlägg. Administratörer och moderatorer får alltid redigera inlägg.',
145066:'Grupper som får skicka personliga meddelanden via e-post. Administratörer och moderatorer får alltid skicka personliga meddelanden via e-post.',
145068:'Grupper som får rapportera inlägg. Administratörer och moderatorer får alltid rapportera inlägg.',
145070:'Användare i dessa grupper får bädda in medier i inlägg. Administratörer och moderatorer får alltid bädda in medier.',
145072:'Grupper som får ladda upp en bakgrundsbild till profilen. Administratörer och moderatorer får alltid ladda upp en bakgrundsbild till profilen.',
145074:'Grupper som får ladda upp en bakgrundsbild till användarkortet. Administratörer och moderatorer får alltid ladda upp en bakgrundsbild till användarkortet.',
145076:'Grupper som får bjuda in användare. Administratörer och moderatorer får alltid bjuda in användare.',
145078:'Grupper som får ignorera andra användare. Administratörer och moderatorer får alltid ignorera andra användare.',
145080:'Grupper som får nämna @here. Administratörer och moderatorer får alltid nämna @here.',
145082:'Grupper som får skapa nya ämnen via e-post. Administratörer och moderatorer får alltid skapa ämnen via e-post.',
145084:'Inlägg från användare som inte tillhör någon av dessa grupper måste godkännas. Inlägg från administratörer och moderatorer godkänns alltid.',
}
plural={
144818:{'one':'Måste vara minst %{count} tecken.','other':'Måste vara minst %{count} tecken.'},
144820:{'one':'Får högst vara %{count} tecken.','other':'Får högst vara %{count} tecken.'},
144912:{'one':'Listan måste innehålla exakt %{count} värde.','other':'Listan måste innehålla exakt %{count} värden.'},
}
src=json.load(open(B/'batch-075-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)|set(plural)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={143618:['https://meta.discourse.org/t/admin-guide-to-tags-in-discourse/121041'],143626:['Progressive Web App (PWA)'],143630:['Gravatar'],143632:['Gravatar','API'],143908:['Powered by Discourse','discourse.org'],145080:['@here']}
errors=[]
for sid,r in byid.items():
 if sid in plural:
  source=r['text'];translated=plural[sid]
  if not isinstance(source,dict) or set(source)!=set(translated):raise SystemExit('plural mismatch '+str(sid))
  e=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:translated['one'],1:translated['other']},comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:'',1:''},comment=r.get('context',''))
  for cat,text in translated.items():
   existing=[x for x in r.get('translations',[]) if x.get('pluralCategoryName')==cat];retained=False
   if existing:
    if len(existing)!=1 or not existing[0].get('isPreTranslated') or existing[0].get('text')!=text:raise SystemExit('existing translation needs manual resolution '+str(sid)+' '+cat)
    retained=True
   forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':source[cat],'identifier':r['identifier'],'context':r.get('context',''),'text':text,'pluralCategoryName':cat,'retainExisting':retained})
 else:
  text=targets[sid]
  if r.get('translations'):raise SystemExit('unexpected existing translation '+str(sid))
  e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
 po.append(e);pot.append(ep)
(B/'batch-075-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-075-reviewed.po'));pot.save(str(B/'batch-075-source.pot'));(B/'batch-075-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem];(B/'batch-075-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
for x in forms:
 r=byid[x['stringId']];srcform=x['source']
 for tag in re.findall(r'<[^>]+>',srcform):
  if tag not in x['text']:errors.append({'id':x['stringId'],'missingMarkup':tag})
 for url in re.findall(r'https?://[^\s\'"<>]+',srcform):
  if url not in x['text']:errors.append({'id':x['stringId'],'missingURL':url})
 for token in re.findall(r'%\{[^}]+\}',srcform):
  if len(re.findall(re.escape(token),x['source']))!=len(re.findall(re.escape(token),x['text'])):errors.append({'id':x['stringId'],'placeholderMismatch':token})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-075-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlTagsAndUrlsCompared':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'pluralStrings':len(plural),'retainedPretranslations':sum(bool(x.get('retainExisting')) for x in forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
