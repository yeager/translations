import json,re,polib
from pathlib import Path
D=Path(__file__).parent;catalog=json.load(open(D/'catalog.json'));src={str(x['stringId']):x for x in catalog['entries']};po=polib.pofile(str(D/'existing-reviewed-with-corrections-new-batch-032.po') )
ph=re.compile(r'%(?:\d+|n|v|m|L\d+|USERPROFILE%|url|notePath%)');tags=re.compile(r'<[^>]+>');issues=[];checked=0
for e in po:
 if not e.msgctxt or not e.msgctxt.startswith('Crowdin:'):continue
 sid=e.msgctxt[8:];s=src.get(sid)
 if not s:issues.append({'id':sid,'kind':'source-missing'});continue
 source=s['source']; forms=e.msgstr_plural if e.msgid_plural else {'other':e.msgstr}
 if isinstance(source,dict): sourceforms=source
 else: sourceforms={'other':source}
 if e.msgid_plural and not isinstance(source,dict): issues.append({'id':sid,'kind':'plural-source-mismatch'});continue
 for form,target in forms.items():
  if not target:continue
  sf=sourceforms.get(form,sourceforms.get('other',''));checked+=1
  if sorted(ph.findall(sf))!=sorted(ph.findall(target)):issues.append({'id':sid,'form':form,'kind':'placeholder','source':ph.findall(sf),'target':ph.findall(target)})
  if sorted(tags.findall(sf))!=sorted(tags.findall(target)):issues.append({'id':sid,'form':form,'kind':'markup','source':tags.findall(sf),'target':tags.findall(target)})
  if sf.count('&')!=target.count('&'):issues.append({'id':sid,'form':form,'kind':'accelerator','sourceCount':sf.count('&'),'targetCount':target.count('&')})
  if sf.count('\\n')!=target.count('\\n'):issues.append({'id':sid,'form':form,'kind':'escaped-newline'})
  if sf.count('\n')!=target.count('\n'):issues.append({'id':sid,'form':form,'kind':'newline'})
  if sf[:1].isspace()!=target[:1].isspace() or sf[-1:].isspace()!=target[-1:].isspace():issues.append({'id':sid,'form':form,'kind':'boundary-whitespace'})
out={'checkedAt':__import__('time').strftime('%Y-%m-%dT%H:%M:%SZ',__import__('time').gmtime()),'translatedFormsChecked':checked,'issues':issues,'passed':not issues};(D/'structural-check-reviewed-full-new-batch-032.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'translatedFormsChecked':checked,'issueCount':len(issues),'passed':not issues},ensure_ascii=False))
