import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
257542:'Objektet i granskningskön hittades inte',
257544:'En avslagsmotivering krävs för den här åtgärden',
257546:'Den här webbplatsinställningen kräver uttrycklig bekräftelse',
257548:'Uttrycklig bekräftelse krävs för att ändra en webbplatsinställning',
257550:'Webbplatsinställningen har ändrats sedan den lästes',
257552:'Följande beroenden för webbplatsinställningen är inte uppfyllda: %{settings}',
257554:'Den begärda ändringen av webbplatsinställningen skulle inte ändra något',
257556:'Webbplatsinställningen hittades inte',
257558:'Känsliga webbplatsinställningar kan inte läsas eller ändras med det här verktyget',
257560:'Den här typen av webbplatsinställning kan inte ändras med det här verktyget',
257562:'Det gick inte att uppdatera webbplatsinställningen',
257564:'Om du återställer med "reset_to_default" ska argumentet "value" utelämnas',
257566:'Ange argumentet "value" när åtgärden "set" används för en webbplatsinställning',
257568:'Det gick inte att verifiera uppdateringen av webbplatsinställningen',
257572:'Ange minst ett fält i ämnet som ska uppdateras',
257574:'Parametern "top_period" kan bara användas när argumentet "view" är "top" i ämneslistan',
257576:'Uppladdningen hittades inte',
257578:'Uppladdningen är för stor',
257580:'Ange minst ett profilfält att uppdatera',
257582:'Användaren hittades inte',
264660:'Det gick inte att skapa kategorin',
264662:'Borttagningen av kategorin måste bekräftas',
264664:'Kategorinamnet stämmer inte',
264668:'Det gick inte att uppdatera kategorin',
264670:'Ange minst ett fält för kategorin',
264672:'Det gick inte att skapa gruppen',
264674:'Borttagningen av gruppen måste bekräftas',
264676:'Gruppnamnet stämmer inte',
264678:'Ange exakt ett av: usernames, user_ids eller user_emails',
}
plural={264680:{'one':'Välj högst %{count} användare.','other':'Välj högst %{count} användare.'}}
src=json.load(open(B/'batch-069-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)|set(plural)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for sid,r in byid.items():
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 if sid in plural:
  source=r['text'];translated=plural[sid]
  if not isinstance(source,dict) or set(source)!=set(translated):raise SystemExit('plural mismatch '+str(sid))
  e=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:translated['one'],1:translated['other']},comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:'',1:''},comment=r.get('context',''))
  for cat,text in translated.items():forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':source[cat],'identifier':r['identifier'],'context':r.get('context',''),'text':text,'pluralCategoryName':cat})
 else:
  text=targets[sid];e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
 po.append(e);pot.append(ep)
(B/'batch-069-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-069-reviewed.po'));pot.save(str(B/'batch-069-source.pot'));(B/'batch-069-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-069-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
protected={257564:['"value"','"reset_to_default"'],257566:['"value"','"set"'],257574:['"top_period"','"view"','"top"'],264678:['usernames','user_ids','user_emails']}
errors=[]
for x in forms:
 for token in re.findall(r'%\{[^}]+\}',x['source']):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingPlaceholder':token})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-069-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'pluralForms':2,'tmHits':len(hits)},ensure_ascii=False))
