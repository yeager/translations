import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
257480:'Utkastets sekvensnummer stämmer inte',
257484:'Gruppen hittades inte',
257486:'Ogiltigt datum',
257488:'Ogiltig period för användarkatalogen',
257490:'Ogiltigt svarsläge',
257492:'Inlägget hittades inte',
257494:'Användarkatalogen är inaktiverad',
257496:'I vyn "filtered" kan argumentet "filter" användas',
257498:'I vyn "filtered" måste argumentet "filter" innehålla ett värde som inte bara består av blanksteg',
257500:'Urvalsalternativen för inlägg är ogiltiga',
257502:'Sökfrågan är ogiltig',
257504:'Statusen för objektet i granskningskön är ogiltig',
257506:'Typen på objektet i granskningskön är ogiltig',
257508:'Inkorgar för gruppers personliga meddelanden har ingen mapp för skickade meddelanden',
257510:'Uppladdningsdata är inte giltiga base64-data',
257512:'Ange antingen base64-data med ett filnamn eller en enda fjärr-URL',
257514:'Uppladdningstypen stöds inte',
257516:'Uppladdningsadressen måste använda HTTP eller HTTPS',
257518:'Ett anpassat meddelande kan bara användas med en e-postmottagare',
257520:'Gruppaviseringar kan bara användas med en gruppmottagare',
257522:'Deltagaren kunde inte läggas till i det personliga meddelandet',
257524:'Det personliga meddelandet hittades inte',
257526:'Minst en mottagare krävs för det personliga meddelandet',
257528:'Ange exakt en mottagare: en användare, en grupp eller en e-postadress',
257530:'Inläggsversionen hittades inte',
257532:'Åtgärden på objektet i granskningskön misslyckades',
257534:'Åtgärden är inte längre tillgänglig för objektet i granskningskön',
257536:'Uttrycklig bekräftelse krävs för en åtgärd på objekt i granskningskön',
257538:'Objektet i granskningskön har ändrats sedan det hämtades',
257540:'Följande fält kan inte användas för åtgärden på objektet i granskningskön: %{fields}',
}
source=json.load(open(B/'batch-068-current-source-and-translations.json'));byid={x['id']:x for x in source}
if set(targets)!=set(byid):raise SystemExit(f'ID mismatch {set(targets)^set(byid)}')
forms=[]
for sid,text in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
(B/'batch-068-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']));pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-068-reviewed.po'));pot.save(str(B/'batch-068-source.pot'));(B/'batch-068-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-068-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
# Preserve the uncommon API literals and the exact interpolation placeholder.
protected={257496:['"filter"','"filtered"'],257498:['"filter"','"filtered"'],257510:['base64'],257512:['base64','URL'],257516:['HTTP','HTTPS'],257540:['%{fields}']}
errors=[]
for x in forms:
 for token in re.findall(r'%\{[^}]+\}',x['source']):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingPlaceholder':token})
 for token in protected.get(x['stringId'],[]):
  if token not in x['text']:errors.append({'id':x['stringId'],'missingLiteral':token})
 if re.search(r'(.)\1\1',x['text'],re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-068-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'protectedLiterals':protected,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
