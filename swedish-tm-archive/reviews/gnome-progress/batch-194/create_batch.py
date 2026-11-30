from pathlib import Path
from babel.messages.pofile import read_po,write_po
from babel.messages.catalog import Catalog
import glob,re,shutil
root=Path.cwd();bdir=root/'reviews/gnome-progress/batch-194';pot=read_po((bdir/'dialogs.master.pot').open('rb'),locale='sv')
work=read_po((root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po').open('rb'),locale='sv')
orig=read_po(Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po').open('rb'),locale='sv')
seen=set()
for f in glob.glob(str(root/'reviews/gnome-progress/gimp-help-master-dialogs-*.po')):
 if f.endswith('-tm.po'):continue
 try:seen.update(m.id for m in read_po(open(f,'rb'),locale='sv') if m.id)
 except Exception:pass
by={m.id:m for m in work if m.id};old={m.id:m for m in orig if m.id};selected=[]
for m in pot:
 if not m.id or m.id in seen or str(m.id).startswith('@@image:'):continue
 w=by.get(m.id)
 if w and w.string and not isinstance(w.string,(tuple,list)):
  selected.append(w)
  if len(selected)==20:break
if len(selected)!=20:raise SystemExit(f'expected 20, got {len(selected)}')
changed=[m for m in selected if m.id in old and old[m.id].string!=m.string]
if len(changed)!=10:raise SystemExit(f'expected 10 changes, got {len(changed)}')
out=bdir/'gimp-help-master-dialogs-2026-11-30-batch-194';out.mkdir(parents=True,exist_ok=True)
for name,entries in [('original.po',[old[m.id] for m in selected]),('reviewed.po',selected)]:
 c=Catalog(locale='sv',project='gimp-help docs');c.header_comment=''
 for m in entries:c.add(m.id,m.string,locations=m.locations,flags=m.flags,auto_comments=m.auto_comments,user_comments=m.user_comments,context=m.context)
 with (out/name).open('wb') as f:write_po(f,c,width=78,include_lineno=True)
(out/'keys.txt').write_text('\n'.join(str(m.id) for m in selected)+'\n')
# format/markup comparison in source text to translation
issues=[]
for m in selected:
 for pat,name in [(r'<[^>]+>','markup'),(r'%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.\d+)?[diouxXeEfFgGcrs%]','printf')]:
  if re.findall(pat,str(m.id))!=re.findall(pat,str(m.string)):issues.append((m.id,name))
if issues:raise SystemExit(f'markup or format mismatch: {issues}')
(out/'changed-text.txt').write_text('\n'.join(str(m.string) for m in changed)+'\n')
for f in (bdir/'source').glob('*'):shutil.copy2(f,out/f.name)
shutil.copy2(bdir/'dialogs.master.pot',out/'latest.pot');shutil.copy2(bdir/'activity.html',out/'activity.html')
print('reviewed',len(selected),'corrected',len(changed),'new 0')
for m in changed:print(repr(m.id),'->',repr(m.string))
