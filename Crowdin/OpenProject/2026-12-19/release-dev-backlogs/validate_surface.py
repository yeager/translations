import json,re
from pathlib import Path
import polib
D=Path(__file__).parent
p=polib.pofile(str(D/'reviewed-delta.po'))
texts=[]
for e in p:
 values=list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]
 for value in values:
  value=re.sub(r'%\{[^}]+\}', '', value)
  value=re.sub(r'<[^>]+>', '', value)
  texts.append(re.sub(r'\s+',' ',value).strip())
text='\n'.join(x for x in texts if x)
(D/'targets-spellcheck.txt').write_text(text+'\n')
(D/'targets-normalized.txt').write_text(text+'\n')
