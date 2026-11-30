import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
264682:'Den här användaren har ingen väntande medlemsansökan till gruppen',
264684:'Ange antingen before_post_id eller before, inte båda',
264686:'Det krävs en motivering för att ansöka om gruppmedlemskap',
264690:'Det gick inte att uppdatera gruppen',
264692:'Ange minst ett gruppfält att uppdatera',
264694:'Det gick inte att skapa temat',
264696:'Temat hittades inte',
264698:'Det gick inte att uppdatera temat',
264700:'Ange minst ett temafält att uppdatera',
264702:'Det gick inte att skapa användaren',
264704:'Granska användarens väntande godkännande innan kontot inaktiveras.',
271734:'Det gick inte att skapa inlägget',
272624:'Den här anslutningen agerar som %{username} och kan inte skapa innehåll som en annan användare. Utelämna author_username eller använd %{username}.',
272626:'Guiden är inte tillgänglig. Välj en fil i Markdown-format under .skills/ eller docs/developer-guides/ i webbplatsens kodbas (högst 256 KiB).',
272628:'Emojin måste innehålla ett kortkodsnamn, till exempel dog eller paw_prints.',
272630:'Ange confirm som true för att bekräfta att den här specifika modereringsåtgärden har begärts.',
272632:'Ange en motivering som inte är tom eller enbart blanksteg, på högst 300 tecken, och ange duration_days från 1 till %{max}.',
272634:'Det gick inte att verifiera modereringsåtgärden. Läs användarens aktuella status innan du försöker igen.',
272636:'Användaren hittades inte. Ange ett befintligt användarnamn exakt.',
272638:'Ange ett datumintervall på högst %{count} dagar, där start_date är samma dag som eller tidigare än end_date',
272640:'Det gick inte att skapa rapporten',
272642:'Rapporten hittades inte eller är inte tillgänglig',
272644:'Det tog för lång tid att skapa rapporten. Försök med ett kortare datumintervall eller snävare filter.',
272646:'Välj en versionshanterad källfil i någon av de dokumenterade källkatalogerna. Absoluta sökvägar, privat konfiguration och symboliska länkar som leder ut ur kodbasen är inte tillgängliga.',
272648:'Resultatet från källkodsläsningen är för omfattande. Använd en snävare sökning, färre rader eller en fil på högst 2 MiB.',
272650:'Källkodskopian eller den angivna incheckningen är inte tillgänglig. Ingen reservhämtning av den senaste versionen gjordes.',
272652:'Endast fristående teman kan ha underordnade komponenter, och varje child_theme_id måste identifiera en befintlig komponent. Konvertera först ett fristående undertema genom att ange component:true.',
272654:'Det gick inte att kompilera temat; inga ändringar sparades: %{message}',
272656:'Temats JavaScript-paket kunde inte kompileras, möjligen på grund av en annan fil; inga ändringar sparades: %{message}',
}
plural={264688:{'one':'Den här ändringen påverkar även %{count} befintlig medlem. Anropa verktyget igen med update_existing_users för att ange om ändringen ska tillämpas på medlemmen.','other':'Den här ändringen påverkar även %{count} befintliga medlemmar. Anropa verktyget igen med update_existing_users för att ange om ändringen ska tillämpas på dem.'}}
src=json.load(open(B/'batch-070-current-source-and-translations.json'));byid={x['id']:x for x in src}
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
(B/'batch-070-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-070-reviewed.po'));pot.save(str(B/'batch-070-source.pot'));(B/'batch-070-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-070-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
protected={264684:['before_post_id','before'],264688:['update_existing_users'],272624:['author_username'],272626:['.skills/','docs/developer-guides/','256 KiB'],272628:['dog','paw_prints'],272630:['confirm','true'],272632:['duration_days'],272638:['start_date','end_date'],272646:[],272648:['2 MiB'],272652:['child_theme_id','component:true']}
errors=[]
for x in forms:
 for token in re.findall(r'%\{[^}]+\}',x['source']):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingPlaceholder':token})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-070-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'pluralForms':2,'tmHits':len(hits),'errors':errors},ensure_ascii=False))
