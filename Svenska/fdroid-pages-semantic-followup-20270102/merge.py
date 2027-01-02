from pathlib import Path
import json,polib,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-pages.sv.po'
po=polib.pofile(str(dest))
for c in json.loads((p/'changes.json').read_text()):
 e=next(e for e in po if e.msgid==c['source'] and e.msgctxt==c['context'] and not e.obsolete)
 if e.msgstr not in (c['before'],c['after']):raise SystemExit('Concurrent change')
 e.msgstr=c['after']
fd,name=tempfile.mkstemp(dir=dest.parent)
with os.fdopen(fd,'w') as f:f.write(str(po))
os.chmod(name,dest.stat().st_mode & 0o777)
os.replace(name,dest)
print('Merged reviewed entries into full draft')
