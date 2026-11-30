import json,glob,re,polib
from pathlib import Path
B=Path('reviews/discourse-latest/2026-11-30');sources=json.load(open('original/batches/discourse-latest-current-20261130/source-strings.json'));visible=[s for s in sources if not s.get('isHidden') and not s.get('isDuplicate')];assert len(visible)==404
chosen={};source_by={s['id']:s for s in visible}
for p in sorted(glob.glob('reviews/discourse-latest/2026-11-29/batch-*-proposed.json')):
 for x in json.load(open(p)):
  s=source_by[x['stringId']]
  cat=x.get('pluralCategoryName');key=cat or ('one' if isinstance(s['text'],dict) else 'none');entry=chosen.setdefault(x['stringId'],{})
  if key in entry:raise SystemExit('duplicate category previous batch '+str(x['stringId'])+' '+key)
  entry[key]=x['text']
for filename in ['latest-remaining-row-review.json','latest-remaining-61-row-review.json']:
 for x in json.load(open(B/filename))['entries']:
  if x['stringId'] in chosen:raise SystemExit('overlapping review group '+str(x['stringId']))
  source=source_by[x['stringId']]
  if isinstance(source['text'],dict):chosen[x['stringId']]={t['pluralCategoryName']:t['text'] for t in x['existingTranslations']}
  else:chosen[x['stringId']]={'none':x['reviewedText']}
if set(chosen)!=set(source_by):raise SystemExit(f'Coverage mismatch: chosen={len(chosen)}, visible={len(source_by)}, missing={sorted(set(source_by)-set(chosen))[:8]}')
po=polib.POFile();pot=polib.POFile();po.metadata={'Project-Id-Version':'Discourse latest (404 visible strings)','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};pot.metadata={'Project-Id-Version':'Discourse latest (404 visible strings)','Language':'en'};errors=[];rows=[]
for sid,s in source_by.items():
 forms=chosen[sid];
 if isinstance(s['text'],dict):
  if set(forms)!={'one','other'}:errors.append({'id':sid,'error':'plural forms mismatch','categories':list(forms)})
  src_one=s['text']['one'];src_other=s['text']['other'];t_one=forms.get('one','');t_other=forms.get('other','');po.append(polib.POEntry(msgctxt=str(sid),msgid=src_one,msgid_plural=src_other,msgstr_plural={0:t_one,1:t_other},comment=s.get('context','')));pot.append(polib.POEntry(msgctxt=str(sid),msgid=src_one,msgid_plural=src_other,msgstr_plural={0:'',1:''},comment=s.get('context','')));targets=[('one',src_one,t_one),('other',src_other,t_other)]
 else:
  if set(forms)!={'none'}:errors.append({'id':sid,'error':'unexpected plural form'})
  target=forms.get('none','')
  po.append(polib.POEntry(msgctxt=str(sid),msgid=s['text'],msgstr=target,comment=s.get('context','')))
  pot.append(polib.POEntry(msgctxt=str(sid),msgid=s['text'],msgstr='',comment=s.get('context','')))
  targets=[('none',s['text'],target)]
 for cat,src,tgt in targets:
  if set(re.findall(r'%\{[^}]+\}',src))!=set(re.findall(r'%\{[^}]+\}',tgt)):errors.append({'id':sid,'category':cat,'error':'placeholder set mismatch'})
  else:
   for token in set(re.findall(r'%\{[^}]+\}',src)):
    if src.count(token)!=tgt.count(token):errors.append({'id':sid,'category':cat,'error':'placeholder count mismatch','token':token})
  if re.findall(r'<[^>]+>',src)!=re.findall(r'<[^>]+>',tgt):errors.append({'id':sid,'category':cat,'error':'HTML tag mismatch'})
  if re.findall(r'\]\(([^)]+)\)',src)!=re.findall(r'\]\(([^)]+)\)',tgt):errors.append({'id':sid,'category':cat,'error':'Markdown URL mismatch'})
  if src.count('\n')!=tgt.count('\n'):errors.append({'id':sid,'category':cat,'error':'line break mismatch'})
  check=re.sub(r'<[^>]*>|https?://[^\s)\]]+|\.\.\.', '', tgt)
  if re.search(r'([A-Za-zÅÄÖåäö])\1\1',check,re.I):errors.append({'id':sid,'category':cat,'error':'three identical letters','text':tgt})
  if 'plugin' in tgt.lower():errors.append({'id':sid,'category':cat,'error':'forbidden Swedish term plugin','text':tgt})
 rows.append({'stringId':sid,'identifier':s['identifier'],'source':s['text'],'reviewed':forms,'context':s.get('context','')})
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
(B/'latest-reviewed-404.json').write_text(json.dumps({'visibleStringCount':len(rows),'reviewed':rows},ensure_ascii=False,indent=2)+'\n');po.save(str(B/'latest-reviewed-404.po'));pot.save(str(B/'latest-reviewed-404.pot'));(B/'latest-reviewed-404-sv.txt').write_text('\n'.join(t for row in rows for t in row['reviewed'].values())+'\n');(B/'latest-reviewed-404-custom-checks.json').write_text(json.dumps({'visibleStrings':404,'reviewedStrings':len(rows),'markupPlaceholdersPluralsAndLineBreaksChecked':True,'tripleIdenticalLettersChecked':True,'forbiddenPluginTermChecked':True,'errors':errors,'passed':True},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'strings':len(rows),'errors':errors},ensure_ascii=False))
