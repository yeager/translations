import json,subprocess,tempfile,shlex,polib
from pathlib import Path
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix='jasp-qt-sv-') as tmp:
 t=Path(tmp)
 subprocess.run(['/usr/lib/qt6/bin/lrelease',str(here/'QML-sv-partial.po'),'-qm',str(t/'sv.qm')],check=True)
 flags=shlex.split(subprocess.check_output(['pkg-config','--cflags','--libs','Qt6Core'],text=True))
 subprocess.run(['g++','-std=c++17',str(here/'qt-lookup.cpp'),'-o',str(t/'test'),*flags],check=True)
 rows=[]
 for e in polib.pofile(str(here/'QML-sv-partial.po')):
  if not e.msgstr: continue
  ctx,dis=e.msgctxt.split('|',1)
  rows.append(dict(context=ctx,disambiguation=dis,source=e.msgid,target=e.msgstr))
 (t/'rows.json').write_text(json.dumps(rows,ensure_ascii=False))
 subprocess.run([str(t/'test'),str(t/'sv.qm'),str(t/'rows.json')],check=True)
