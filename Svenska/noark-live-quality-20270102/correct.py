from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'));f=polib.POFile();changes=[]
for e in po:
 if 'grupperas in på' in e.msgstr:
  old=e.msgstr;e.msgstr=old.replace('grupperas in på','grupperas på')
  changes.append(dict(source=e.msgid,before=old,after=e.msgstr));f.append(e)
assert len(changes)==2
po.save(str(p/'candidate.po'));f.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(e.msgstr for e in f)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
