import json,polib
from pathlib import Path
a=json.loads(Path('navigation.en.json').read_text());b=json.loads(Path('navigation.sv.json').read_text())
k='reviewCategories.endCardEvidence'
old=b[k];b[k]='Underlag från slutbilder och källor'
Path('navigation.candidate.json').write_text(json.dumps(b,ensure_ascii=False,indent=2)+'\n')
Path('changes.json').write_text(json.dumps([{'key':k,'source':a[k],'old':old,'new':b[k]}],ensure_ascii=False,indent=2))
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
p.append(polib.POEntry(msgctxt=k,msgid=a[k],msgstr=b[k]));p.save('focused.po')
Path('focused.txt').write_text(b[k])
assert set(a)==set(b)
