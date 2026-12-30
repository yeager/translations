import json,re,collections,polib
from pathlib import Path
root=Path(__file__).resolve().parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
en=dict(flat(json.loads(Path('peach-sv-review/original/server/en.json').read_text())))
sv=dict(flat(json.loads(Path('/tmp/peach-server-live-sv.json').read_text())))
candidate=dict(flat(json.loads(Path('peach-server-line-review/candidates/server.sv.json').read_text())))
po=polib.pofile('/tmp/peach-server-live.po')
units={'.'+e.msgctxt:e for e in po if e.msgctxt and not e.obsolete}
code=re.compile(r'`([^`]+)`')
out=polib.POFile();out.metadata=po.metadata
delta=[]
for k in sorted(en.keys()&sv.keys()):
 if not(set(code.findall(en[k]))-set(code.findall(sv[k]))):continue
 if set(code.findall(en[k]))-set(code.findall(candidate[k])):continue
 e=units.get(k)
 if e is None or e.msgstr!=sv[k] or e.fuzzy or e.obsolete:continue
 target=candidate[k]
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=target))
 delta.append(dict(key=k,source=en[k],before=sv[k],after=target,webate_source=e.msgid))
out.save(str(root/'server.po'))
(root/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(delta))
