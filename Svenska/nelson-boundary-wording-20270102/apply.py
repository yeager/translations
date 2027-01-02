from pathlib import Path
import json,polib
p=Path(__file__).parent
root=p.parent/'nelson-source-coverage-20270101'
web=p.parent/'nelson-weblate-reconcile-20270102'
def read(f):return json.loads(f.read_text())
def write(f,d):f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
fix=read(p/'fixes.json');cache=read(root/'translations.json');methods=read(root/'methods.json');over=read(root/'reviewed-overrides.json')
candidate=read(web/'sv-candidate.json');qa=read(web/'reviewed-qa.json')
assert all(k in cache or k in candidate for k in fix)
changes=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fix.items():
 before=candidate.get(k,cache.get(k))
 changes.append(dict(source=k,before=before,after=v))
 if k in cache:cache[k]=v;methods[k]='reviewed-override';over[k]=v
 if k in candidate:qa[k]=v
 po.append(polib.POEntry(msgid=k,msgstr=v))
for n,d in [('translations.json',cache),('methods.json',methods),('reviewed-overrides.json',over)]:write(root/n,d)
write(web/'reviewed-qa.json',qa)
for f in root.glob('*en_US.json'):
 src=read(f);dest=root/f.name.replace('en_US','sv_SE');out=read(dest)
 assert src.keys()==out.keys()
 for k,v in src.items():
  if (v or k) in fix:out[k]=fix[v or k]
 write(dest,out)
write(p/'changes.json',changes)
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(fix.values())+'\n')
