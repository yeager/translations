import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={240652:'Ämnen i offentliga kategorier',240654:'Ämnen utan svar',240656:'Ämnen med endast en deltagare',240658:'Sortera inlägg',240662:'Äldsta inläggen',240666:'Äldsta ämnena',240668:'Flest gillningar',240670:'Högsta antalet inlägg som ska visas'}
source=json.load(open(B/'batch-065-current-source-and-translations.json'));byid={x['id']:x for x in source}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
forms=[]
for sid,text in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
(B/'batch-065-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']));pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-065-reviewed.po'));pot.save(str(B/'batch-065-source.pot'));(B/'batch-065-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-065-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
errors=[x['stringId'] for x in forms if re.search(r'(.)\1\1',x['text'],re.I)]
(B/'batch-065-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'tripleLetters':errors,'errors':[],'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit('triple letters '+str(errors))
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
