from pathlib import Path
from babel.messages.pofile import read_po, write_po
from babel.messages.catalog import Catalog
import glob,re,hashlib,json,shutil
root=Path.cwd(); bdir=root/'reviews/gnome-progress/batch-193'
pot=read_po((bdir/'dialogs.master.pot').open('rb'),locale='sv')
work_path=root/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po'
work=read_po(work_path.open('rb'),locale='sv')
original_path=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po')
original=read_po(original_path.open('rb'),locale='sv')
seen=set()
for f in glob.glob(str(root/'reviews/gnome-progress/gimp-help-master-dialogs-*.po')):
 if f.endswith('-tm.po'): continue
 try:c=read_po(open(f,'rb'),locale='sv')
 except Exception:continue
 seen.update(m.id for m in c if m.id)
byid={m.id:m for m in work if m.id};old={m.id:m for m in original if m.id}
selected=[]
for m in pot:
 if not m.id or m.id in seen or str(m.id).startswith('@@image:'):continue
 w=byid.get(m.id)
 if w is None or not w.string or isinstance(w.string,(tuple,list)):continue
 selected.append(w)
 if len(selected)==20:break
if len(selected)!=20:raise SystemExit(f'expected 20, got {len(selected)}')
selected_ids={m.id for m in selected}
orig_entries=[old[x] for x in selected_ids if x in old]
# Maintain POT order
orig_entries=[old[m.id] for m in selected if m.id in old]
changed=[m for m in selected if m.id in old and old[m.id].string!=m.string]
if len(changed)!=9:raise SystemExit(f'expected 9 changes, got {len(changed)}')
mini=Catalog(locale='sv',project='gimp-help docs')
mini.header_comment=''
for m in selected:
 mini.add(m.id,m.string,locations=m.locations,flags=m.flags,auto_comments=m.auto_comments,user_comments=m.user_comments,context=m.context)
out=bdir/'gimp-help-master-dialogs-2026-11-30-batch-193';out.mkdir(parents=True,exist_ok=True)
for name,entries in [('original.po',orig_entries),('reviewed.po',selected)]:
 c=Catalog(locale='sv',project='gimp-help docs');c.header_comment=''
 for m in entries:c.add(m.id,m.string,locations=m.locations,flags=m.flags,auto_comments=m.auto_comments,user_comments=m.user_comments,context=m.context)
 with (out/name).open('wb') as f:write_po(f,c,width=78,include_lineno=True)
(out/'keys.txt').write_text('\n'.join(str(m.id) for m in selected)+'\n')
# Strip and compare markup/placeholder tokens in batch entries.
issues=[]
for m in selected:
 src=str(m.id); tgt=str(m.string)
 for pattern,name in [(r'<[^>]+>','markup'),(r'%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.\d+)?[diouxXeEfFgGcrs%]','printf')]:
  if re.findall(pattern,src)!=re.findall(pattern,tgt):issues.append({'id':src,'check':name,'source':re.findall(pattern,src),'target':re.findall(pattern,tgt)})
if issues:raise SystemExit(json.dumps(issues,ensure_ascii=False,indent=2))
(out/'changed-text.txt').write_text('\n'.join(str(m.string) for m in changed)+'\n')
for file in ['images-dialog.xml','histogram-dialog.xml','gimp.master.sv.po']:
 shutil.copy2(bdir/'source'/file,out/file)
shutil.copy2(bdir/'dialogs.master.pot',out/'latest.pot');shutil.copy2(bdir/'activity.html',out/'activity.html')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
print('selected',len(selected),'changed',len(changed),'markup/placeholders',len(issues))
for m in changed:print(repr(m.id),'->',repr(m.string))
