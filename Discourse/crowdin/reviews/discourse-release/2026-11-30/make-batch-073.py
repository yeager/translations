import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
221597:"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' måste vara ett giltigt datum och klockslag.",
221599:'måste vara ett giltigt datum och klockslag',
244446:'resolve_group_membership kan bara användas med type: list',
244448:'resolve_group_membership kräver list_type: group',
244450:'resolve_group_membership kan bara användas med type: groups i object schemas. Ogiltig egenskap: %{property}',
249204:"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' måste vara ett ikonnamn.",
249206:'måste vara ett ikonnamn',
272740:"Schemat '%{schema}' har översättningsbara fält och måste deklarera en egenskap 'translation_key' med typen string och värdet required: true.",
272742:"Den översättningsbara egenskapen '%{property}' måste ha typen string.",
272744:"Alternativet translations för '%{path}' måste vara en mappning.",
272746:"Värdet för default_locale vid '%{path}' måste vara ett språk som stöds; angivet värde: %{value}.",
272748:"Identifieraren vid '%{path}' (%{value}) måste börja med en gemen bokstav från a till z och endast innehålla gemena bokstäver från a till z, siffror och understreck och vara högst 80 tecken lång.",
272750:"Identifieraren '%{value}' vid '%{path}' används redan i den här samlingen.",
272752:"Översättningsnyckeln '%{path}' överskrider 400 byte.",
272754:"Det översättningsbara fältet eller samlingen '%{path}' måste börja med en gemen bokstav från a till z och endast innehålla gemena bokstäver från a till z, siffror och understreck.",
272756:'Objektinställningen %{setting} reserverar %{key} för sin text. Byt namn på inställningen eller flytta översättningarna i språkfilerna ut ur det här namnområdet innan du sparar.',
272758:'Värdet måste vara en JSON-array med objekt.',
}
plural={
144806:{'one':'får innehålla högst %{count} taggnamn','other':'får innehålla högst %{count} taggnamn'},
144808:{'one':"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' måste vara minst %{count} tecken lång.",'other':"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' måste vara minst %{count} tecken lång."},
144810:{'one':'måste vara minst %{count} tecken långt','other':'måste vara minst %{count} tecken långt'},
144812:{'one':"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' får vara högst %{count} tecken lång.",'other':"Egenskapen vid JSON Pointer-sökvägen '%{property_json_pointer}' får vara högst %{count} tecken lång."},
144814:{'one':'måste vara högst %{count} tecken långt','other':'måste vara högst %{count} tecken långt'},
}
src=json.load(open(B/'batch-073-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)|set(plural)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for sid,r in byid.items():
 if sid in plural:
  source=r['text'];translated=plural[sid]
  if not isinstance(source,dict) or set(source)!=set(translated):raise SystemExit('plural mismatch '+str(sid))
  e=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:translated['one'],1:translated['other']},comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:'',1:''},comment=r.get('context',''))
  for cat,text in translated.items():
   existing=[x for x in r.get('translations',[]) if x.get('pluralCategoryName')==cat]
   retained=False
   if existing:
    if len(existing)!=1 or not existing[0].get('isPreTranslated') or existing[0].get('text')!=text:raise SystemExit('existing translation needs manual resolution '+str(sid)+' '+cat)
    retained=True
   forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':source[cat],'identifier':r['identifier'],'context':r.get('context',''),'text':text,'pluralCategoryName':cat,'retainExisting':retained})
 else:
  text=targets[sid]
  if r.get('translations'):raise SystemExit('unexpected existing translation '+str(sid))
  e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
 po.append(e);pot.append(ep)
(B/'batch-073-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-073-reviewed.po'));pot.save(str(B/'batch-073-source.pot'));(B/'batch-073-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-073-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
protected={sid:['JSON Pointer'] for sid in [144808,144784,144788,144792,144796,144800,144804,221597,249204]}
protected.update({244446:['resolve_group_membership','type: list'],244448:['resolve_group_membership','list_type: group'],244450:['resolve_group_membership','type: groups','%{property}'],272740:["'%{schema}'","'translation_key'",'string','required: true'],272742:["'%{property}'",'string'],272744:['translations',"'%{path}'"],272746:['default_locale',"'%{path}'",'%{value}'],272748:["'%{path}'","(%{value})"],272750:["'%{value}'","'%{path}'"],272752:["'%{path}'"],272754:["'%{path}'"],272756:['%{setting}','%{key}']})
errors=[]
for x in forms:
 for token in re.findall(r'%\{[^}]+\}',x['source']):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingPlaceholder':token,'category':x.get('pluralCategoryName')})
  if len(re.findall(re.escape(token),x['source']))!=len(re.findall(re.escape(token),x['text'])):errors.append({'id':x['stringId'],'placeholderCount':token,'category':x.get('pluralCategoryName')})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if x['source'].count('`')!=x['text'].count('`'):errors.append({'id':x['stringId'],'backtickMismatch':True})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-073-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'pluralStrings':len(plural),'retainedPretranslations':sum(bool(x.get('retainExisting')) for x in forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
