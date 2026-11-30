import json,re,polib
from pathlib import Path
B=Path('reviews/discourse-latest/2026-11-30');src=json.load(open(B/'batch-009-current-source-and-translations.json'));d=json.load(open(B/'batch-009-draft.json'));assert set(map(int,d))=={x['id'] for x in src};forms=[];po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse latest','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse latest','Language':'en'};err=[]
for s in src:
 v=d[str(s['id'])];tr=s['translations']
 if len(tr)!=1 or tr[0]['text']!=v:err.append({'id':s['id'],'old':tr,'new':v})
 forms.append({'stringId':s['id'],'fileId':s['fileId'],'languageId':'sv','source':s['text'],'identifier':s['identifier'],'context':s.get('context',''),'text':v})
 po.append(polib.POEntry(msgctxt=str(s['id']),msgid=s['text'],msgstr=v,comment=s.get('context','')));pot.append(polib.POEntry(msgctxt=str(s['id']),msgid=s['text'],msgstr='',comment=s.get('context','')))
 for token in set(re.findall(r'%\{[^}]+\}',s['text'])):
  if s['text'].count(token)!=v.count(token):err.append({'id':s['id'],'placeholder':token})
 if s['text'].count('\n')!=v.count('\n'):err.append({'id':s['id'],'linebreak mismatch':True})
 if re.findall(r'<[^>]+>',s['text'])!=re.findall(r'<[^>]+>',v):err.append({'id':s['id'],'html mismatch':True})
 if re.search(r'(.)\1\1',v,re.I):err.append({'id':s['id'],'triple letters':v})
 if s['text']=='new-channel' and not re.fullmatch(r'[a-z]+-[a-z]+',v):err.append({'id':s['id'],'slug style':v})
 if re.match(r'.*[.!?…]$',s['text']) and not re.match(r'.*[.!?…]$',v):err.append({'id':s['id'],'terminal punctuation mismatch':v})
(B/'batch-009-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-009-reviewed.po'));pot.save(str(B/'batch-009-source.pot'));(B/'batch-009-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n');(B/'batch-009-custom-checks.json').write_text(json.dumps({'strings':len(forms),'htmlPlaceholdersLinebreaksStyleChecked':True,'errors':err,'passed':not err},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'strings':len(forms),'errors':err},ensure_ascii=False));
if err:raise SystemExit(1)
