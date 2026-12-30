import ast,re,polib
from pathlib import Path
src=Path('../../console-shelf-pr3-fix/native/src/localization.cpp').read_text()
pat=r'"(?:\\.|[^"\\])*"'
p=polib.POFile()
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for a,b in re.findall(r'\{\s*('+pat+r')\s*,\s*('+pat+r')\s*\}',src):
 s,t=ast.literal_eval(a),ast.literal_eval(b)
 p.append(polib.POEntry(msgid=s,msgstr=t))
p.save('catalog.po')
Path('swedish.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('Entries',len(p),'unsupported',[(e.msgid, sorted(set(c for c in e.msgstr if ord(c)>255))) for e in p if any(ord(c)>255 for c in e.msgstr)])
