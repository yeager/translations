from pathlib import Path
from collections import Counter
import json,re,polib
root=Path(__file__).parent
tokens=re.compile(r'<[^>]+>|https?://[^\s"<>]+|%\([^)]+\)[a-z]|%[sd]|\{[^{}]+\}')
report={}
combined=polib.POFile()
texts=[]
for name in ('django','djangojs'):
 p=polib.pofile(str(root/(name+'.sv.po')))
 bad=[]
 for e in p:
  if not e.msgid: continue
  for i,t in (e.msgstr_plural.items() if e.msgid_plural else [(0,e.msgstr)]):
   src=e.msgid_plural if i==1 and e.msgid_plural else e.msgid
   if Counter(tokens.findall(src))!=Counter(tokens.findall(t)): bad.append(e.msgid)
  entry=polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,msgctxt=name+':'+(e.msgctxt or ''),msgstr=e.msgstr,msgstr_plural=dict(e.msgstr_plural))
  combined.append(entry)
  texts.extend(e.msgstr_plural.values() if e.msgid_plural else [e.msgstr])
 report[name]={'entries':len(p),'untranslated':sum(not e.translated() for e in p),'markup_or_placeholder_mismatches':len(bad)}
 assert not bad and all(e.translated() for e in p)
combined.save(str(root/'focused.po'))
(root/'text.txt').write_text('\n'.join(texts)+'\n')
(root/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
