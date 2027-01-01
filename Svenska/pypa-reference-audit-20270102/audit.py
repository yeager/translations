import re,polib,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
role=re.compile(r':(ref|doc|term|py:[a-z]+|std:[a-z]+):`([^`]+)`')
def refs(s):
 return [(t, v.rsplit('<',1)[-1].rstrip('>').strip() if '<' in v else v.lstrip('~')) for t,v in role.findall(s)]
items=[]
for e in po:
 a,b=refs(e.msgid),refs(e.msgstr)
 if e.msgstr and a and sorted(a)!=sorted(b):
  items.append(dict(source=e.msgid,target=e.msgstr,source_refs=a,target_refs=b))
(p/'candidates.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
print('Entries',len(po),'reference mismatches',len(items))
for x in items[:25]:
 print('SRC',str(x['source_refs'])[:200],'SV',str(x['target_refs'])[:200])
