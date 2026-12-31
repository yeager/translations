from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-versioning-faq-review-20261231/website-docs.sv.po'))
rules={851: [['och föregående omgång under', 'och se föregående omgång under']], 856: [['och får många binära skillnader', 'och hittar många skillnader mellan binärfilerna']], 860: [['de är bästa praxis', 'de är en bra praxis']], 862: [['sina SHA1-kontrollsummor', 'sina SHA-1-kontrollsummor']], 864: [['stå värd för en egen spegel', 'driva en egen spegel']], 868: [['I andra fall', 'I alla andra fall']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(850,869)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
