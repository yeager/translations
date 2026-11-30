import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
272658:'Ange css eller javascript. Utelämna oförändrade argument; ange en tom sträng uttryckligen för att ta bort en hanterad fil.',
272660:'Temats kod har ändrats sedan den hämtades. Anropa discourse_get_theme och använd aktuellt code_revision innan du redigerar.',
272662:'Temakoden måste vara text på högst 65 536 tecken per fil.',
272664:'Fältet har ingen sökväg till en temafil som stöds och läses därför inte in. För CSS på sidor använder du target common och name scss. För JavaScript-moduler använder du target extra_js med ett filnamn som slutar på .js. Använd helst discourse_set_theme_code för kod direkt i fältet.',
272666:'Ange antingen ett värde direkt eller ett upload_id, inte båda.',
272668:'Okänd typ av temafält: "%{type}".',
272670:'Uppladdningen hittades inte. Använd ett befintligt uppladdnings-ID som uppladdningsverktyget har returnerat.',
272672:'Fältet %{name} kräver en sträng i value med källkod som anges direkt, eller ett upload_id för en uppladdningsvariabel. Om du vill ta bort ett befintligt fält anger du uttryckligen en tom sträng för value.',
272674:'Fältet %{name} innehåller källkod direkt. Lägg koden i value och utelämna upload_id; uppladdnings-ID:n stöds bara för uppladdningsvariabler för teman. För CSS/JavaScript bör du använda discourse_set_theme_code.',
272676:'Endast komponenter kan kopplas till överordnade teman, och varje parent_theme_id måste motsvara ett befintligt fristående tema. Ange component:true för att först göra temat till en komponent, antingen separat eller i samma uppdatering.',
272678:'Bekräfta den här temaåtgärden innan du fortsätter',
272680:'Temats namn har ändrats. Hämta aktuella temauppgifter igen innan du fortsätter',
272682:'Det gick inte att ta bort temat. Standardteman och systemteman kan inte tas bort',
272684:'Ange exakt en källadress: en URL till ett Git-arkiv eller ett base64-kodat temapaket',
272686:'Ange bara alternativ som gäller för den valda temakällan',
272688:'Installation från Git-arkiv kör temamigreringar. Stäng inte av migreringarna och bekräfta att de får köras',
272690:'Import av temakomponenter kräver migreringar. Aktivera och bekräfta migreringarna, eller välj att inte importera några komponenter',
272692:'Temat har inget Git-arkiv',
272694:'Temats arkivadress har ändrats. Hämta aktuella temauppgifter igen innan du fortsätter',
272696:'Ange ett värde när du ställer in en temainställning och utelämna det när du återställer inställningen',
272698:'Gruppen med taggar hittades inte',
272700:'En eller flera angivna taggar kunde inte användas. Använd giltiga taggnamn eller ursprungliga tagg-ID:n.',
272702:'En eller flera angivna taggar finns inte',
272704:'En eller flera behörighetsgrupper finns inte',
272706:'För att skapa taggar från namn måste du ange allow_tag_creation=true. Använd tagg-ID:n för att välja befintliga taggar',
272708:'Ange minst ett fält i gruppen med taggar att uppdatera',
272710:'Bekräfta borttagningen och ange gruppens exakta aktuella namn',
272712:'Temainställningen %{name} kräver ett värde av typen %{type}',
272714:'Temat deklarerar inte den här inställningen',
272716:'Temat deklarerar inte en eller flera av översättningsnycklarna',
272718:'Bekräfta åtgärden med %{field}=true innan du fortsätter',
272720:'Webhookens destination, aktiveringsstatus eller händelsestatus har ändrats. Hämta uppgifterna igen innan du fortsätter.',
272722:'Det gick inte att slå upp destinationsvärdens namn. Kontrollera värdnamnet och försök igen.',
272724:'Den här händelsen kan inte skickas igen. Använd pingverktyget för pinghändelser.',
272726:'Händelsen tillhör inte den här webhooken eller är inte längre tillgänglig',
272728:'Ange en HTTP- eller HTTPS-destination utan inloggningsuppgifter i URL:en och utan fragment',
272730:'Ange minst ett webhookfält med ett värde som skiljer sig från det nuvarande',
272732:'Webhooken hittades inte',
272734:'Ett eller flera ID:n i %{field} är okända eller otillgängliga',
272736:'En webhook med jokertecken kan inte samtidigt ha enskilda händelsetyper valda',
}
src=json.load(open(B/'batch-071-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for sid,r in byid.items():
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 text=targets[sid];e=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context',''));ep=polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context',''));po.append(e);pot.append(ep)
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
(B/'batch-071-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-071-reviewed.po'));pot.save(str(B/'batch-071-source.pot'));(B/'batch-071-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-071-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
protected={272658:['css','javascript'],272660:['discourse_get_theme','code_revision'],272664:['target common','name scss','target extra_js','.js','discourse_set_theme_code'],272666:['upload_id'],272668:['%{type}'],272672:['%{name}','upload_id','value'],272674:['%{name}','value','upload_id','discourse_set_theme_code'],272676:['parent_theme_id','component:true'],272684:['Git','base64'],272686:[],272688:['Git'],272690:[],272692:['Git'],272694:[],272706:['allow_tag_creation=true'],272712:['%{name}','%{type}'],272718:['%{field}=true'],272728:['HTTP','HTTPS'],272734:['%{field}']}
errors=[]
for x in forms:
 for token in re.findall(r'%\{[^}]+\}',x['source']):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingPlaceholder':token})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-071-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
