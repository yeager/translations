from pathlib import Path
from babel.messages.pofile import read_po, write_po
from babel.messages.catalog import Catalog
import glob, hashlib, re, json
work_path=Path('reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po')
orig_path=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po')
work=read_po(work_path.open('rb'),locale='sv'); orig=read_po(orig_path.open('rb'),locale='sv')
seen=set()
for f in glob.glob('reviews/gnome-progress/gimp-help-master-dialogs-*.po'):
 if f.endswith('-tm.po'): continue
 try: c=read_po(open(f,'rb'),locale='sv')
 except Exception: continue
 seen.update(m.id for m in c if m.id)
selected=[]
for m in work:
 if not m.id or not m.string or m.id in seen or isinstance(m.string,(tuple,list)) or str(m.id).startswith('@@image:'): continue
 selected.append(m)
 if len(selected)==20: break
om={m.id:m for m in orig if m.id}
if len(selected)!=20: raise SystemExit(f'expected 20, got {len(selected)}')
def mini(entries):
 c=Catalog(locale='sv', project='gimp-help docs', msgid_bugs_address='')
 c.header_comment=''
 for m in entries:
  c.add(m.id,m.string,locations=m.locations,flags=m.flags,auto_comments=m.auto_comments,user_comments=m.user_comments,context=m.context)
 return c
orig_entries=[om[m.id] for m in selected]
new_entries=list(selected)
base=Path('reviews/gnome-progress')
out_base=base/'batch-192'/'gimp-help-master-dialogs-2026-11-30-batch-192'
out_base.mkdir(parents=True,exist_ok=True)
for d,entries in [('original',orig_entries),('reviewed',new_entries)]:
 with (out_base/f'{d}.po').open('wb') as f: write_po(f,mini(entries),width=78,include_lineno=True)
# exact changed rows and source text
changed=[]
for o,n in zip(orig_entries,new_entries):
 if o.string!=n.string: changed.append((o,n))
Path(out_base/'changed-text.txt').write_text('\n'.join(str(n.string) for _,n in changed)+'\n')
# copy source snapshots
import shutil
shutil.copy('reviews/gnome-progress/batch-192/source/import-file-formats.xml',out_base/'import-file-formats.xml')
shutil.copy('reviews/gnome-progress/batch-192/source/images-dialog.xml',out_base/'images-dialog.xml')
shutil.copy('reviews/gnome-progress/batch-192/source/gimp.master.sv.po',out_base/'gimp.master.sv.po')
shutil.copy('reviews/gnome-progress/batch-192/dialogs.master.pot',out_base/'latest.pot')
shutil.copy('reviews/gnome-progress/batch-192/activity.html',out_base/'activity.html')
# store selected entry ids for traceability
(out_base/'keys.txt').write_text('\n'.join(str(m.id) for m in selected)+'\n')
# Compare markup and printf placeholders for affected translations.
issues=[]
for o,n in zip(orig_entries,new_entries):
 src=str(n.id)
 src_tags=re.findall(r'<[^>]+>|@@image:',src)
 dst_tags=re.findall(r'<[^>]+>|@@image:',str(n.string))
 if src_tags!=dst_tags: issues.append({'msgid':src,'src_tags':src_tags,'dst_tags':dst_tags})
print('entries',len(selected),'changed',len(changed),'new',0,'markup_issues',len(issues))
for o,n in changed: print(repr(n.id),repr(o.string),'->',repr(n.string))
if issues: print(json.dumps(issues,ensure_ascii=False,indent=2)); raise SystemExit(1)
print('changed names:')
