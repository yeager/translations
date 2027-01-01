from pathlib import Path
import polib,json,re,collections,shutil
p=Path(__file__).parent;w=p.parent
rel='delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'
base=polib.pofile(str(w/'tuxemon-arachne-terminology-20270101'/rel))
en=polib.pofile(str(w/'tuxemon-sv-current/base.en.po'))
english={e.msgid:e.msgstr for e in en if e.msgid and not e.obsolete}
idx={e.msgid:e for e in base if e.msgid and not e.obsolete}
assert idx.keys()==english.keys()
changes=[]
for folder in ['tuxemon-dialogue-followup-20270101','tuxemon-dialogue-context-20270101']:
 for c in json.loads((w/folder/'changes.json').read_text()):
  k=c['key']
  if k not in idx:raise ValueError(k)
  if idx[k].msgstr==c['after']:continue
  if idx[k].msgstr!=c['before']:raise ValueError('Conflicting review '+k)
  idx[k].msgstr=c['after'];changes.append({'key':k,'review':folder,'before':c['before'],'after':c['after']})
focus=polib.pofile(str(w/'tuxemon-technique-followup/review.po'))
for e in focus:
 k=e.msgctxt
 assert k in idx
 if english[k]!=e.msgid:
  changes.append({'key':k,'review':'technique-followup','reason':'source collision; retained existing All In wording after checking item slug and learn_tm effect','source':e.msgid,'development_source':english[k]});continue
 if idx[k].msgstr!=e.msgstr:
  changes.append({'key':k,'review':'technique-followup','before':idx[k].msgstr,'after':e.msgstr})
  idx[k].msgstr=e.msgstr
for k,c in json.loads((p/'reviewed-dialogue.json').read_text()).items():
 assert idx[k].msgstr==c['before'],k
 idx[k].msgstr=c['after']
 changes.append({'key':k,'review':'dialogue-fidelity','before':c['before'],'after':c['after']})
for k,c in json.loads((p/'reviewed-bestiary.json').read_text()).items():
 assert idx[k].msgstr==c['before'],k
 idx[k].msgstr=c['after']
 changes.append({'key':k,'review':'bestiary-fidelity','before':c['before'],'after':c['after']})
out=p/rel;out.parent.mkdir(parents=True,exist_ok=True);base.save(str(out))
(p/'changes.json').write_text(json.dumps([{('message_id' if k=='key' else k):v for k,v in c.items()} for c in changes],ensure_ascii=False,indent=2)+'\n')
# Weblate uses a different, smaller set of source keys. Transfer only
# source-matched reviewed changes and retain its independently reviewed text.
web=polib.pofile(str(w/'tuxemon-weblate-aligned-20261231/sv.po'))
raw=(w/'tuxemon-weblate-aligned-20261231/live-source-en.po').read_text()
raw=re.sub(r'^#(?=[A-Za-z])','# ',raw,flags=re.M)
raw=re.sub(r'^((?:msgid|msgstr(?:\[\d+\])?|msgctxt)\s+"(?:[^"\\]|\\.)*")\s+#.*$',r'\1',raw,flags=re.M)
wenglish={e.msgid:e.msgstr for e in polib.pofile(raw) if e.msgid}
norm=lambda s:' '.join(s.split())
transferred=[];conflicts=[]
for e in web:
 if e.msgid not in {c['key'] for c in changes}:continue
 c=next(c for c in changes if c['key']==e.msgid)
 if 'after' not in c:continue
 if norm(wenglish.get(e.msgid,''))!=norm(english[e.msgid]):
  conflicts.append({'key':e.msgid,'reason':'source differs'});continue
 if norm(e.msgstr)==norm(c['before']):
  e.msgstr=c['after'];transferred.append(e.msgid)
 elif norm(e.msgstr)!=norm(c['after']):
  conflicts.append({'key':e.msgid,'reason':'independent Weblate wording'})
web.save(str(p/'weblate-sv.po'))
(p/'web-transfer.json').write_text(json.dumps({'transferred':transferred,'conflicts':conflicts},ensure_ascii=False,indent=2)+'\n')
print('Development entries',len(idx),'merged edits',len(changes),'Weblate transferred',len(transferred),'conflicts',len(conflicts))
