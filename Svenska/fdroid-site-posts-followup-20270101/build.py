import polib,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-website-readiness-20261231/website-posts.sv.po'))
replacements=[
 ('en ny tagen bild','en nytagen bild'),
 ('42 timmar i månaden av min tid','42 timmar av min tid i månaden'),
]
changes=[];texts=[]
for e in po:
 for before,after in replacements:
  if before in e.msgstr:
   old=e.msgstr;e.msgstr=e.msgstr.replace(before,after)
   changes.append({'source':e.msgid,'before':old,'after':e.msgstr})
   texts.append(e.msgstr)
assert len(changes)==2,len(changes)
po.save(str(p/'website-posts.sv.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'changed.txt').write_text('\n'.join(texts)+'\n')
