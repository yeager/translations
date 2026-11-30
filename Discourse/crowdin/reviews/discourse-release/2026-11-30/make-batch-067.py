import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
213383:'Visa ämnen där alla angivna användare deltar (separerade med plustecken)',
213385:'Filtrera ämnen efter grupper',
213387:'Visa ämnen med deltagare från någon av de angivna grupperna (kommaseparerade)',
213389:'Visa ämnen med deltagare från alla angivna grupper (separerade med plustecken)',
213477:'Visa osedda ämnen',
213479:'Uteslut ämnen där angivna användare har deltagit',
214179:'Filtrera ämnen i dina personliga listor',
214331:'Filtrera ämnen efter ursprungligt språk',
214333:'Visa ämnen som ursprungligen skrevs på något av de angivna språken (kommaseparerade)',
214335:'Uteslut ämnen som ursprungligen skrevs på ett visst språk',
214585:'Visa ämnen skapade av en viss användare eller grupp',
214589:'Visa ämnen skapade av någon av de angivna användarna eller grupperna (kommaseparerade)',
229133:'Visa ämnen som bokmärktes före ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
229135:'Visa ämnen som bokmärktes efter ett visst datum (YYYY-MM-DD eller antal dagar sedan)',
240672:'Visa ämnen utan svar',
240674:'Visa ämnen med endast en deltagare',
244566:'Uteslut ämnen med deltagare från vissa grupper',
257746:'Visa ämnen med ett visst ID',
257748:'Visa ämnen i angiven ordning (kommaseparerade ID:n)',
257750:'Visa ämnen som är schemalagda att publiceras i en kategori',
257752:'Visa ämnen utan taggar',
257754:'Sortera efter antal svar (flest först)',
257756:'Sortera efter antal svar (minst först)',
}
source=json.load(open(B/'batch-067-current-source-and-translations.json'));byid={x['id']:x for x in source}
if set(targets)!=set(byid):raise SystemExit(f'ID mismatch {set(targets)^set(byid)}')
forms=[]
for sid,text in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
(B/'batch-067-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']));pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-067-reviewed.po'));pot.save(str(B/'batch-067-source.pot'));(B/'batch-067-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-067-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
errors=[]
for x in forms:
 if 'YYYY-MM-DD' in x['source'] and x['text'].count('YYYY-MM-DD')!=1:errors.append({'id':x['stringId'],'error':'date token changed'})
 prose=x['text'].replace('YYYY-MM-DD','')
 if re.search(r'(.)\1\1',prose,re.I):errors.append({'id':x['stringId'],'error':'triple identical letters'})
(B/'batch-067-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'protectedTokens':['YYYY-MM-DD'],'tripleLettersInProse':0,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
