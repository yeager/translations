import polib
from pathlib import Path
work=Path('reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po');p=polib.pofile(str(work));before=polib.pofile('reviews/gnome-progress/batch-146/work-before.po');beforemap={(e.msgctxt,e.msgid):e for e in before if not e.obsolete};batch=polib.POFile();batch.metadata=p.metadata.copy()
for e in p:
 if e.obsolete:continue
 old=beforemap.get((e.msgctxt,e.msgid))
 if e.msgid.startswith('@@image:') and old and (old.msgstr!=e.msgid or 'fuzzy' in old.flags):
  e.msgstr=e.msgid;e.flags=[f for f in e.flags if f!='fuzzy'];batch.append(e)
 if e.msgid.startswith('\nbackground-image: linear-gradient(') and old and old.msgstr!=e.msgid:
  e.msgstr=e.msgid;e.flags=[f for f in e.flags if f!='fuzzy'];batch.append(e)
print('reviewed technical entries',len(batch));batch.save('reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-146-tm.po');p.save(str(work))
