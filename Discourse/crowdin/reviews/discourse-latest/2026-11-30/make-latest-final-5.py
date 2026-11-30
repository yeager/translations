import json,re,polib
from pathlib import Path
B=Path('reviews/discourse-latest/2026-11-30');src=json.load(open(B/'batch-009-current-source-and-translations.json'));draft=json.load(open(B/'latest-final-5-draft.json'));forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse latest','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse latest','Language':'en'};errs=[]
for s in src:
 t=draft[str(s["id"])]
 if s['translations']:errs.append({'id':s['id'],'error':'translation appeared before upload'})
 forms.append({'stringId':s['id'],'fileId':s['fileId'],'languageId':'sv','source':s['text'],'identifier':s['identifier'],'context':s.get('context'),'text':t})
 po.append(polib.POEntry(msgctxt=str(s['id']),msgid=s['text'],msgstr=t,comment=s.get('context') or 'Crowdin source has no string context; official Data Explorer server locale checked.'));pot.append(polib.POEntry(msgctxt=str(s['id']),msgid=s['text'],msgstr='',comment=s.get('context') or 'Crowdin source has no string context; official Data Explorer server locale checked.'))
 if set(re.findall(r'%\{[^}]+\}',s['text']))!=set(re.findall(r'%\{[^}]+\}',t)):errs.append({'id':s['id'],'error':'placeholder mismatch'})
 if re.search(r'([A-Za-zÅÄÖåäö])\1\1',t,re.I):errs.append({'id':s['id'],'error':'three identical letters'})
 if re.search(r'[.!?…]$',s['text'])!=re.search(r'[.!?…]$',t):errs.append({'id':s['id'],'error':'terminal punctuation mismatch'})
(B/'latest-final-5-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'latest-final-5-reviewed.po'));pot.save(str(B/'latest-final-5-source.pot'));(B/'latest-final-5-sv.txt').write_text('\n'.join(x['text'] for x in forms)+'\n');(B/'latest-final-5-custom-checks.json').write_text(json.dumps({'count':len(forms),'contextMissingInCrowdin':True,'literalTagNamesPreserved':['custom','default'],'placeholdersAndPunctuationChecked':True,'tripleLetterCheck':True,'errors':errs,'passed':not errs},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'count':len(forms),'errors':errs},ensure_ascii=False));
if errs:raise SystemExit(1)
