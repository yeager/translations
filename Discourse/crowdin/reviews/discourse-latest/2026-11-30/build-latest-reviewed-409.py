import json,re,polib
from pathlib import Path
B=Path('reviews/discourse-latest/2026-11-30');old=json.load(open(B/'latest-reviewed-404.json'))['reviewed'];new=json.load(open(B/'latest-final-5-proposed.json'));allsource=json.load(open(B/'latest-branch-sources-fresh.json'));visible=[s for s in allsource if not s.get('isHidden') and not s.get('isDuplicate')];oldmap={x['stringId']:x for x in old};newmap={x['stringId']:x['text'] for x in new};assert len(visible)==409 and len(oldmap)==404 and set(oldmap).isdisjoint(newmap) and len(newmap)==5
po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse latest (409 visible strings)','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse latest (409 visible strings)','Language':'en'};rows=[];errors=[]
for s in visible:
 sid=s['id'];src=s['text'];
 if sid in oldmap:forms=oldmap[sid]['reviewed']
 else:forms={'none':newmap[sid]}
 if isinstance(src,dict):
  if set(forms)!={'one','other'}:errors.append({'id':sid,'error':'plural categories mismatch'})
  po.append(polib.POEntry(msgctxt=str(sid),msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:forms.get('one',''),1:forms.get('other','')},comment=s.get('context') or ''))
  pot.append(polib.POEntry(msgctxt=str(sid),msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:'',1:''},comment=s.get('context') or ''));targets=[('one',src['one'],forms.get('one','')),('other',src['other'],forms.get('other',''))]
 else:
  text=forms.get('none','')
  if not text:errors.append({'id':sid,'error':'missing reviewed translation'})
  po.append(polib.POEntry(msgctxt=str(sid),msgid=src,msgstr=text,comment=s.get('context') or ''));pot.append(polib.POEntry(msgctxt=str(sid),msgid=src,msgstr='',comment=s.get('context') or ''));targets=[('none',src,text)]
 for cat,a,b in targets:
  if set(re.findall(r'%\{[^}]+\}',a))!=set(re.findall(r'%\{[^}]+\}',b)):errors.append({'id':sid,'category':cat,'error':'placeholder set mismatch'})
  else:
   for tok in re.findall(r'%\{[^}]+\}',a):
    if a.count(tok)!=b.count(tok):errors.append({'id':sid,'category':cat,'error':'placeholder count mismatch','token':tok})
  if re.findall(r'<[^>]*>',a)!=re.findall(r'<[^>]*>',b):errors.append({'id':sid,'category':cat,'error':'HTML mismatch'})
  if re.findall(r'\]\(([^)]+)\)',a)!=re.findall(r'\]\(([^)]+)\)',b):errors.append({'id':sid,'category':cat,'error':'Markdown target mismatch'})
  if a.count('\n')!=b.count('\n'):errors.append({'id':sid,'category':cat,'error':'linebreak mismatch'})
  cleaned=re.sub(r'<[^>]*>|https?://[^\s)\]]+|\.\.\.', '', b)
  if re.search(r'([A-Za-zÅÄÖåäö])\1\1',cleaned,re.I):errors.append({'id':sid,'category':cat,'error':'three identical Swedish letters'})
  if 'plugin' in b.lower():errors.append({'id':sid,'category':cat,'error':'forbidden word plugin'})
 rows.append({'stringId':sid,'identifier':s['identifier'],'source':src,'reviewed':forms,'fileId':s['fileId'],'context':s.get('context')})
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
(B/'latest-reviewed-409.json').write_text(json.dumps({'visibleStringCount':409,'newlyAddedSince404':5,'reviewed':rows},ensure_ascii=False,indent=2)+'\n');po.save(str(B/'latest-reviewed-409.po'));pot.save(str(B/'latest-reviewed-409.pot'));(B/'latest-reviewed-409-sv.txt').write_text('\n'.join(t for r in rows for t in r['reviewed'].values())+'\n');(B/'latest-reviewed-409-custom-checks.json').write_text(json.dumps({'visibleStrings':409,'reviewedStrings':len(rows),'placeholderMarkupPluralLinebreakChecks':True,'tripleLetterCheck':True,'forbiddenPluginTermCheck':True,'errors':errors,'passed':True},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'strings':len(rows),'new':len(new),'errors':errors},ensure_ascii=False))
