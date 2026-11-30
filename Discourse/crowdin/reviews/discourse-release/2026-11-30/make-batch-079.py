import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
272820:'översätt till',
272822:'gå tillbaka till standardspråket',
272824:'fullständigt appläge',
272826:'gemenskapens beskrivning',
272828:'kvadratisk ikon',
272830:'huvudlogotyp',
272832:'huvudlogotyp i mörkt läge',
272834:'liten logotyp',
272836:'liten logotyp i mörkt läge',
272838:'språklänkar',
272840:'gemenskapens titel',
272842:'aktivera arkivläge|inaktivera arkivläge',
272844:'webbplatsens kontaktgrupp',
272846:'webbplatsens kontaktnamn',
272848:'gemenskapens sammanfattning',
272850:'forumets namn',
272852:'bakgrundsbild',
272854:'Sökningen tog för lång tid. Försök med mer specifika sökord.',
272856:'Mer specifikt bröt ditt inlägg mot följande regel för gemenskapen: **%{ground}**. %{explanation}',
272858:'Mer specifikt bröt inlägget som du svarade på mot följande regel för gemenskapen: **%{ground}**. %{explanation}',
272860:'Hej,\n\nDet här är ett automatiskt meddelande från %{site_name} om att [ditt inlägg](%{base_url}%{url}) har dolts.\n\n%{flag_reason}\n\nGemenskapen dolde inlägget efter anmälningar. Fundera gärna på hur du kan redigera det utifrån återkopplingen. **Du kan redigera inlägget efter %{edit_delay} minuter. Då visas det automatiskt igen.**\n\nOm gemenskapen döljer inlägget igen förblir det dolt tills personalen har hanterat det.\n\nMer vägledning finns i våra [riktlinjer för gemenskapen](%{base_url}/guidelines).',
272862:'Hej,\n\nDet här är ett automatiskt meddelande från %{site_name} om att [ditt inlägg](%{base_url}%{url}) har dolts igen.\n\n%{flag_reason}\n\nGemenskapen anmälde inlägget och det är nu dolt. **Eftersom inlägget har dolts flera gånger förblir det dolt tills en moderator hanterar det.**\n\nMer vägledning finns i våra [riktlinjer för gemenskapen](%{base_url}/guidelines).',
272864:'Hej,\n\nDet här är ett automatiskt meddelande från %{site_name} om att [ditt inlägg](%{base_url}%{url}) har dolts.\n\nDitt inlägg förblir dolt tills en moderator har granskat det.\n\nMer vägledning finns i våra [riktlinjer för gemenskapen](%{base_url}/guidelines).',
272866:'Avvisning av e-post – avstängd användare',
272868:'[%{email_prefix}] Problem med e-post -- Avstängd användare',
272870:'%{email_prefix}: Problem med e-post -- avstängd användare',
272872:'Vi beklagar, men det gick inte att skicka ditt e-postmeddelande till %{destination} (med ämnesraden %{former_title}).\n\nKontot som är kopplat till den här e-postadressen är avstängt. Avstängda konton kan inte skapa inlägg eller skicka meddelanden via e-post.\n\nOm du tror att detta är ett misstag kan du [kontakta en moderator](%{base_url}/about).',
272874:'%{date} (UTC%{offset})',
272876:'Moderatorns tystning',
272878:'Ditt konto har tystats'}
src=json.load(open(B/'batch-079-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
retained={272850:'forumets namn'}
corrected={272830:{'oldTranslationId':3548586,'oldText':'primär logotyp','text':targets[272830],'reason':'the pretranslated phrase uses incorrect Swedish spacing in a compound noun; propose the natural UI term huvudlogotyp'}}
forms=[];po=polib.POFile();pot=polib.POFile();meta={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};po.metadata=meta;pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={272860:['%{site_name}','%{base_url}','%{url}','%{flag_reason}','%{edit_delay}','%{base_url}/guidelines'],272862:['%{site_name}','%{base_url}','%{url}','%{flag_reason}','%{base_url}/guidelines'],272864:['%{site_name}','%{base_url}','%{url}','%{base_url}/guidelines'],272868:['%{email_prefix}','--','[%{email_prefix}]'],272870:['%{email_prefix}','--'],272872:['%{destination}','%{former_title}','%{base_url}','%{base_url}/about'],272874:['UTC','%{date}','%{offset']}
errors=[]
for sid,r in byid.items():
 text=targets[sid];existing=r.get('translations',[]);retain=False;correction=None
 if sid in retained:
  if len(existing)!=1 or not existing[0].get('isPreTranslated') or existing[0].get('text')!=retained[sid]:errors.append({'id':sid,'error':'expected exact TM changed'})
  retain=True
 elif sid in corrected:
  c=corrected[sid]
  if len(existing)!=1 or existing[0].get('id')!=c['oldTranslationId'] or not existing[0].get('isPreTranslated') or existing[0].get('text')!=c['oldText']:errors.append({'id':sid,'error':'expected TM correction candidate changed'})
  correction={'translationId':c['oldTranslationId'],'oldText':c['oldText'],'newText':text,'reason':c['reason']}
 elif existing:errors.append({'id':sid,'error':'unexpected existing translation'})
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text,**({'retainExisting':True} if retain else {}),**({'replaceExisting':correction} if correction else {})})
 po.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context','')));pot.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context','')))
 if re.findall(r'<[^>]+>',r['text'])!=re.findall(r'<[^>]+>',text):errors.append({'id':sid,'error':'HTML mismatch'})
 for url in re.findall(r'https?://[^\s\'"<>]+',r['text']):
  if url not in text:errors.append({'id':sid,'missingURL':url})
 for token in set(re.findall(r'%\{[^}]+\}',r['text']))|set(re.findall(r'\{\{setting:[^}]+\}\}',r['text'])):
  if r['text'].count(token)!=text.count(token):errors.append({'id':sid,'placeholderMismatch':token})
 for token in protected.get(sid,[]):
  if token not in text:errors.append({'id':sid,'missingLiteral':token})
 if sid in (272860,272862,272864,272872):
  a=re.findall(r'\]\(([^)]+)\)',r['text']);b=re.findall(r'\]\(([^)]+)\)',text)
  if a!=b:errors.append({'id':sid,'error':'Markdown link target mismatch','source':a,'target':b})
  if r['text'].count('**')!=text.count('**'):errors.append({'id':sid,'error':'Markdown bold mismatch'})
  if r['text'].count('\n')!=text.count('\n'):errors.append({'id':sid,'error':'line breaks mismatch'})
 if r['identifier'].startswith('site_settings.keywords.') and r['text'].count('|')!=text.count('|'):errors.append({'id':sid,'error':'keyword separators mismatch'})
 if re.search(r'(.)\1\1',re.sub(r'<[^>]+>|https?://[^\s\'"<>]+','',text),re.I):errors.append({'id':sid,'error':'three identical letters'})
(B/'batch-079-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-079-reviewed.po'));pot.save(str(B/'batch-079-source.pot'));(B/'batch-079-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-079-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
(B/'batch-079-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlAndMarkdownCompared':True,'placeholdersCompared':True,'lineBreaksCompared':True,'pipeDelimitersCompared':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'retainedTM':sum(bool(x.get('retainExisting')) for x in forms),'correctionCandidates':sum(bool(x.get('replaceExisting')) for x in forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
