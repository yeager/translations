import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
200631:'Visa ämnen i offentliga kategorier',
200633:'Visa fästa ämnen',
200635:'Visa ämnen som du har bokmärkt',
200637:'Visa ämnen som du bevakar',
200639:'Visa ämnen som du följer',
200641:'Visa tystade ämnen',
200643:'Visa ämnen med normal aviseringsnivå',
200645:'Visa ämnen där du bevakar första inlägget',
200647:'Sortera efter senaste aktivitet (nyast först)',
200649:'Sortera efter senaste aktivitet (äldst först)',
200651:'Sortera efter kategorinamn (Ö–A)',
200653:'Sortera efter kategorinamn (A–Ö)',
200655:'Sortera efter skapandedatum (nyast först)',
200657:'Sortera efter skapandedatum (äldst först)',
200659:'Sortera efter datum för senaste inlägget (nyast först)',
200661:'Sortera efter datum för senaste inlägget (äldst först)',
200663:'Sortera efter antal gillningar (flest först)',
200665:'Sortera efter antal gillningar (minst först)',
200667:'Sortera efter gillningar på första inlägget (flest först)',
200669:'Sortera efter gillningar på första inlägget (minst först)',
200671:'Sortera efter antal deltagare (flest först)',
200673:'Sortera efter antal deltagare (minst först)',
200675:'Sortera efter rubrik (Ö–A)',
200677:'Sortera efter rubrik (A–Ö)',
200679:'Sortera efter antal visningar (flest först)',
200681:'Sortera efter antal visningar (minst först)',
200683:'Sortera efter senaste läsning (senast först)',
200685:'Sortera efter senaste läsning (längst sedan först)',
204103:'Visa nya ämnen och ämnen med nya svar',
204105:'Visa ämnen med nya svar',
204107:'Visa nya ämnen',
213375:'Sortera efter poäng för heta ämnen (högst först)',
213377:'Sortera efter poäng för heta ämnen (lägst först)',
213379:'Filtrera ämnen efter deltagare',
213381:'Visa ämnen där någon av de angivna användarna deltar (kommaseparerade)',
}
source=json.load(open(B/'batch-066-current-source-and-translations.json'));byid={x['id']:x for x in source}
if set(targets)!=set(byid):raise SystemExit(f'ID mismatch {set(targets)^set(byid)}')
forms=[]
for sid,text in targets.items():
 r=byid[sid]
 if r.get('translations'):raise SystemExit('not missing '+str(sid))
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text})
(B/'batch-066-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
for x in forms:
 po.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr=x['text'],comment=x['context']));pot.append(polib.POEntry(msgctxt=str(x['stringId']),msgid=x['source'],msgstr='',comment=x['context']))
po.save(str(B/'batch-066-reviewed.po'));pot.save(str(B/'batch-066-source.pot'));(B/'batch-066-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-066-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
errors=[x['stringId'] for x in forms if re.search(r'(.)\1\1',x['text'],re.I)]
(B/'batch-066-custom-checks.json').write_text(json.dumps({'checkedStrings':len(forms),'checkedForms':len(forms),'tripleLetters':errors,'errors':[],'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit('triple letters '+str(errors))
print(json.dumps({'strings':len(forms),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
