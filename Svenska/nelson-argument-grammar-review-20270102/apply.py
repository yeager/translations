from pathlib import Path
import json,polib
p=Path(__file__).parent
root=p.parent/'nelson-source-coverage-20270101'
def read(f):return json.loads(f.read_text())
def write(f,d):f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
fix=read(p/'fixes.json')
cache=read(root/'translations.json');methods=read(root/'methods.json');over=read(root/'reviewed-overrides.json')
assert all(methods.get(k)=='reused-local-draft' for k in fix)
changes=[dict(source=k,before=cache[k],after=v) for k,v in fix.items()]
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fix.items():
 cache[k]=v;methods[k]='reviewed-override';over[k]=v
 po.append(polib.POEntry(msgid=k,msgstr=v))
for n,d in [('translations.json',cache),('methods.json',methods),('reviewed-overrides.json',over)]:write(root/n,d)
for f in root.glob('*en_US.json'):
 source=read(f);dest=root/f.name.replace('en_US','sv_SE');out=read(dest)
 assert source.keys()==out.keys()
 for k,v in source.items():
  if (v or k) in fix:out[k]=fix[v or k]
 write(dest,out)
write(p/'changes.json',changes)
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(fix.values())+'\n')
