import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
240582:'Visa inlägg i en viss kategori',
240584:'Visa inlägg i någon av de angivna kategorierna (kommaseparerade)',
240586:'Uteslut inlägg från en viss kategori',
240588:'Visa endast inlägg i den överordnade kategorin, inte i underkategorierna',
240590:'Uteslut inlägg i själva kategorin, men behåll inlägg i dess underkategorier',
240592:'Visa inlägg med en viss tagg',
240594:'Visa inlägg med någon av de angivna taggarna (kommaseparerade)',
240596:'Uteslut inlägg med en viss tagg',
240598:'Visa inlägg av en viss användare',
240600:'Visa inlägg av någon av de angivna användarna (kommaseparerade)',
240602:'Visa inlägg skrivna av medlemmar i en viss grupp',
240604:'Visa inlägg skrivna av medlemmar i någon av de angivna grupperna (kommaseparerade)',
240606:'Visa inlägg i angivna ämnen',
240608:'Uteslut inlägg från angivna ämnen',
240610:'Visa inlägg skapade efter ett datum (YYYY-MM-DD eller antal dagar sedan)',
240612:'Visa inlägg skapade före ett datum (YYYY-MM-DD eller antal dagar sedan)',
240614:'Visa inlägg i ämnen som skapats efter ett datum (YYYY-MM-DD eller antal dagar sedan)',
240616:'Visa inlägg i ämnen som skapats före ett datum (YYYY-MM-DD eller antal dagar sedan)',
240618:'Visa inlägg som innehåller något av de angivna sökorden',
240620:'Visa inlägg i ämnen som innehåller något av de angivna sökorden',
240622:'Filtrera inlägg efter typ eller placering',
240624:'Endast vanliga inlägg',
240626:'Alla synliga inläggstyper',
240628:'Endast första inlägget i varje ämne',
240630:'Endast svar',
240632:'Endast inlägg med moderatoråtgärder',
240634:'Endast korta åtgärdsinlägg',
240636:'Endast viskningsinlägg',
240638:'Filtrera inlägg efter ämnets status',
240640:'Öppna ämnen',
240642:'Stängda ämnen',
240644:'Arkiverade ämnen',
240646:'Listade ämnen',
240648:'Ej listade ämnen',
240650:'Raderade ämnen',
}
source=json.load(open(B/'batch-064-current-source-and-translations.json'));byid={r['id']:r for r in source}
if set(targets)!=set(byid):raise SystemExit(f'ID mismatch {set(targets)^set(byid)}')
forms=[]
for sid,target in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit(f'not missing {sid}')
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':target})
(B/'batch-064-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']))
 pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-064-reviewed.po'));pot.save(str(B/'batch-064-source.pot'))
(B/'batch-064-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-064-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
errors=[]
for x in forms:
 if 'YYYY-MM-DD' in x['source'] and x['text'].count('YYYY-MM-DD')!=1:errors.append({'id':x['stringId'],'error':'date token changed'})
 prose=x['text'].replace('YYYY-MM-DD','')
 if re.search(r'(.)\1\1',prose,re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-064-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'protectedTokens':['YYYY-MM-DD'],'tripleLettersInProse':0,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
