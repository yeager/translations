import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
200547:'Filtrera ämnen efter status',
200551:'Sortera ämnen efter ett visst fält',
200553:'Visa ämnen i en viss kategori',
200555:'Visa ämnen i någon av de angivna kategorierna (kommaseparerade)',
200557:'Uteslut ämnen från en viss kategori',
200559:'Visa ämnen endast i den överordnade kategorin, utan underkategorier',
200561:'Uteslut ämnen i själva kategorin, men behåll ämnen i underkategorierna',
200563:'Visa ämnen med en viss tagg',
200565:'Visa ämnen med någon av de angivna taggarna (kommaseparerade)',
200567:'Visa ämnen med alla angivna taggar (separerade med plustecken)',
200569:'Uteslut ämnen med en viss tagg',
200577:'Visa ämnen med taggar som ingår i en viss grupp',
200579:'Uteslut ämnen med taggar som ingår i en viss grupp',
200581:'Visa ämnen vars senaste aktivitet var före ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200583:'Visa ämnen vars senaste aktivitet var efter ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200585:'Visa ämnen som skapats före ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200587:'Visa ämnen som skapats efter ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200595:'Visa ämnen vars senaste inlägg skrevs före ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200597:'Visa ämnen vars senaste inlägg skrevs efter ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
200599:'Visa ämnen med minst så många gillningar',
200601:'Visa ämnen med högst så många gillningar',
200603:'Visa ämnen där det första inlägget har minst så många gillningar',
200605:'Visa ämnen där det första inlägget har högst så många gillningar',
200607:'Visa ämnen med minst så många inlägg',
200609:'Visa ämnen med högst så många inlägg',
200611:'Visa ämnen med minst så många deltagare',
200613:'Visa ämnen med högst så många deltagare',
200615:'Visa ämnen med minst så många visningar',
200617:'Visa ämnen med högst så många visningar',
200619:'Visa öppna ämnen (inte stängda eller arkiverade)',
200621:'Visa stängda ämnen',
200623:'Visa arkiverade ämnen',
200625:'Visa listade (synliga) ämnen',
200627:'Visa ej listade (dolda) ämnen',
200629:'Visa raderade ämnen (om du har behörighet)',
}
sources=json.load(open(B/'batch-063-current-source-and-translations.json'));byid={r['id']:r for r in sources}
if set(targets)!=set(byid):raise SystemExit(f'ID mismatch {set(targets)^set(byid)}')
forms=[]
for sid,target in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit(f'not missing {sid}')
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':target})
(B/'batch-063-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']))
 pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-063-reviewed.po'));pot.save(str(B/'batch-063-source.pot'))
(B/'batch-063-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
# Query exact source matches from the Discourse Swedish TMX. Treat them only as review hints.
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-063-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
# Exact protected date-format token; no triple identical letters in Swedish prose.
errors=[]
for x in forms:
 if 'YYYY-MM-DD' in x['source'] and x['text'].count('YYYY-MM-DD')!=1:errors.append({'id':x['stringId'],'error':'date token changed'})
 prose=x['text'].replace('YYYY-MM-DD','')
 if re.search(r'(.)\1\1',prose,re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
(B/'batch-063-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'protectedTokens':['YYYY-MM-DD'],'tripleLettersInProse':0,'errors':errors,'passed':True},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
