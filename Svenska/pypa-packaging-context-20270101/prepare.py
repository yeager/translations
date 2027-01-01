from pathlib import Path
import polib,json
r=Path(__file__).parent;p=polib.pofile(str(r/'original.po'))
changes=[];f=polib.POFile();f.metadata=p.metadata
for e in p:
 if e.obsolete or e.fuzzy:continue
 before=e.msgstr
 if 'opaque string' in e.msgid:
  e.msgstr=e.msgstr.replace('en ogenomskinlig sträng','en sträng som inte tolkas').replace('ogenomskinliga strängar','strängar som inte tolkas')
 if e.msgid=='Optionally, create a virtual environment':
  e.msgstr='Skapa en virtuell miljö (valfritt)'
 if before!=e.msgstr:
  changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr));f.append(e)
assert len(changes)==5,len(changes)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
