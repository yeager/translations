from pathlib import Path
import polib,json
d=Path(__file__).parent
base=polib.pofile(str(d.parent/'fdroid-website-docs-sv-review/base.po'))
p=polib.pofile(str(d.parent/'fdroid-format-corrections-review-20261231/website-docs.sv.po'))
assert len(base)==len(p)
for old,new in [
 ('Det förinstallerade startskärmsappen','Den förinstallerade startskärmsappen'),
 ('hämta ett annat','hämta en annan'),
]:
 assert old in p[949].msgstr
 p[949].msgstr=p[949].msgstr.replace(old,new)

delta=polib.POFile();delta.metadata=p.metadata
changes=[]
for i,(a,b) in enumerate(zip(base,p,strict=True)):
 assert (a.msgid,a.msgctxt,a.msgid_plural)==(b.msgid,b.msgctxt,b.msgid_plural)
 if a.msgstr!=b.msgstr:
  changes.append(dict(index=i,source=b.msgid,before=a.msgstr,after=b.msgstr))
  delta.append(polib.POEntry(msgctxt=str(i),msgid=b.msgid,msgstr=b.msgstr))
p.save(str(d/'website-docs.sv.po'))
delta.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
