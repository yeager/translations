import json,re,polib
from pathlib import Path
D=Path(__file__).parent;catalog=json.load(open(D/'catalog.json')); by={str(e['stringId']):e for e in catalog['entries']};fix=json.load(open(D/'corrections-new-batch-024.json'));full=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-023.po')); fullby={e.msgctxt.removeprefix('Crowdin:'):e for e in full if e.msgctxt and e.msgctxt.startswith('Crowdin:')}
ph=re.compile(r'%(?:\d+|n|L\d+|USERPROFILE%)');tags=re.compile(r'<[^>]+>');issues=[];payload=[];review=[];po=['msgid ""\nmsgstr ""\n"Project-Id-Version: QOwnNotes\\n"\n"Language: sv\\n"\n"Language-Team: Swedish <sv@li.org>\\n"\n"Last-Translator: Swedish localization contributors\\n"\n"PO-Revision-Date: 2026-12-19 00:00+0000\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n']
def q(s):return '"'+str(s).replace('\\','\\\\').replace('"','\\"').replace('\t','\\t').replace('\r','\\r').replace('\n','\\n')+'"'
for d in fix:
 sid=str(d['stringId']);src=by[sid]['source'];entry=fullby.get(sid)
 if not entry:issues.append({'id':sid,'issue':'missing existing PO entry'});continue
 if isinstance(src,dict):
  plural=d['plural']; targetforms=plural; sourceforms=src
  if set(targetforms)!=set(sourceforms):issues.append({'id':sid,'issue':'plural forms differ'});continue
  e=entry
  e.flags=[x for x in e.flags if x!='fuzzy'];e.msgstr='';e.msgstr_plural={0:plural['one'],1:plural['other']}
  po.extend([f'#: Crowdin string ID {sid}\n',f'msgctxt {q("Crowdin:"+sid)}\n','msgid '+q(src['one'])+'\n','msgid_plural '+q(src['other'])+'\n','msgstr[0] '+q(plural['one'])+'\n','msgstr[1] '+q(plural['other'])+'\n\n'])
  for cat in ('one','other'):
   for label,rx in [('placeholder',ph),('markup',tags)]:
    if sorted(rx.findall(src[cat]))!=sorted(rx.findall(plural[cat])):issues.append({'id':sid,'form':cat,'issue':label})
   payload.append({'stringId':int(sid),'pluralCategoryName':cat,'text':plural[cat]})
  review.append({'stringId':int(sid),'source':src,'plural':plural,'oldPlural':by[sid].get('pluralTranslations'),'context':by[sid].get('context','')})
 else:
  target=d['target'];e=entry;e.flags=[x for x in e.flags if x!='fuzzy'];e.msgstr=target
  for label,rx in [('placeholder',ph),('markup',tags)]:
   if sorted(rx.findall(src))!=sorted(rx.findall(target)):issues.append({'id':sid,'issue':label,'source':rx.findall(src),'target':rx.findall(target)})
  if src.count('\n')!=target.count('\n'):issues.append({'id':sid,'issue':'newline','source':src.count('\n'),'target':target.count('\n')})
  if src[:1].isspace()!=target[:1].isspace() or src[-1:].isspace()!=target[-1:].isspace():issues.append({'id':sid,'issue':'boundary whitespace'})
  po.extend([f'#: Crowdin string ID {sid}\n',f'msgctxt {q("Crowdin:"+sid)}\n','msgid '+q(src)+'\n','msgstr '+q(target)+'\n\n']);payload.append({'stringId':int(sid),'text':target})
  review.append({'stringId':int(sid),'source':src,'target':target,'oldText':by[sid].get('translation'),'context':by[sid].get('context','')})
if issues:raise SystemExit(json.dumps({'issues':issues},ensure_ascii=False))
# Add the new untranslated items to the same locally reviewed full catalog.
newdelta=polib.pofile(str(D/'new-batch-024-delta.po'))
for ne in newdelta:
 if not ne.msgid: continue
 sid=ne.msgctxt.removeprefix('Crowdin:'); e=fullby.get(sid)
 if not e: issues.append({'id':sid,'issue':'new string missing from reviewed full PO'}); continue
 if (e.msgid,e.msgid_plural)!=(ne.msgid,ne.msgid_plural): issues.append({'id':sid,'issue':'new string source mismatch'}); continue
 if e.msgstr or any(e.msgstr_plural.values()): issues.append({'id':sid,'issue':'new string already translated in full PO'}); continue
 e.msgstr=ne.msgstr; e.msgstr_plural=dict(ne.msgstr_plural)
if issues: raise SystemExit(json.dumps({'issues':issues},ensure_ascii=False))
(D/'existing-reviewed-with-corrections-new-batch-024.po').write_text(str(full))
(D/'corrections-new-batch-024-delta.po').write_text(''.join(po))
(D/'corrections-new-batch-024-proposed.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(D/'corrections-new-batch-024-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'correctedStrings':len(fix),'forms':len(payload),'issues':issues},ensure_ascii=False))
