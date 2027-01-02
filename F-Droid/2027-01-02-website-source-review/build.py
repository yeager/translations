from pathlib import Path
import polib,json
p=Path(__file__).parent
old=polib.pofile(str(p/'prior-docs.sv.po'))
source=polib.pofile(str(p/'extracted-docs.pot'))
def key(e):return e.msgctxt,e.msgid,e.msgid_plural
idx={key(e):e for e in old}
added=sorted((key(e) for e in source if key(e) not in idx),key=str)
assert len(added)==13
texts=json.loads((p/'new-text-sv.json').read_text())
assert len(texts)==10
new={k:k[1] for k in added[:3]}
new.update(zip(added[3:],texts))
assert all('\n' in k[1] for k in added[:3])
focus=polib.POFile();focus.metadata=old.metadata.copy()
source.metadata=old.metadata.copy()
for e in source:
 k=key(e)
 if k in idx:
  e.msgstr=idx[k].msgstr;e.msgstr_plural=dict(idx[k].msgstr_plural)
 else:
  assert not e.msgid_plural
  e.msgstr=new[k]
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
 e.flags=[f for f in e.flags if f!='fuzzy']
assert all(e.translated() for e in source)
source.save(str(p/'docs.source-aligned.sv.po'))
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Source entries',len(source),'new',len(focus),'unchanged code',3)
