from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-alt-review-20261231/website-posts.sv.po'))
rules={81: [['en perfekt dag att tillkännage', 'den perfekta dagen att tillkännage']], 82: [['den inbyggda standardbutiken för två viktiga Android-ROM-projekt', 'standardbutiken som är inbyggd i två viktiga Android-ROM-projekt']], 56: [['Så för F-Droid appar till Kuba','Så tar F-Droid appar till Kuba']], 87: [['i vyn Appdetaljer', 'i vyn med appinformation']], 93: [['Det stöds nu mycket bättre', 'Detta stöds nu mycket bättre']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(20)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
