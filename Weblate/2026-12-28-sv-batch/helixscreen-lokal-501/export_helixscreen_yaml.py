import json,pathlib,polib,yaml,collections,re
p=polib.pofile('helixscreen-reviewed-500.po')
m=json.loads(pathlib.Path('blocked-draft-input/helixscreen/helixscreen/manifest.json').read_text())
assert len(m)==len(p)==7750
out={}
for i,e in enumerate(p):
 key=m[i]['source']
 assert key==e.msgid and key not in out
 out[key]=e.msgstr
data={'locale':'sv','translations':out}
f=pathlib.Path('helixscreen-sv-local-draft.yml')
f.write_text(yaml.safe_dump(data,allow_unicode=True,sort_keys=False,width=1000000))
assert yaml.safe_load(f.read_text())==data
up=yaml.safe_load(pathlib.Path('/tmp/helixscreen-source-review-20261229/translations/en.yml').read_text())['translations']
print('Export',len(out),'upstream',len(up),'new upstream',len(set(up)-set(out)),'obsolete',len(set(out)-set(up)))
