import json,pathlib,re,polib
p=pathlib.Path(__file__).parent
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k if p else k)
 elif isinstance(x,str):yield p,x
po=polib.POFile()
po.metadata={"Content-Type":"text/plain; charset=UTF-8","Content-Transfer-Encoding":"8bit","MIME-Version":"1.0","Language":"sv"}
for f in sorted(p.glob('*.en.json')):
 a=dict(flat(json.loads(f.read_text()))); b=dict(flat(json.loads(f.with_name(f.name.replace('.en.','.sv.')).read_text())))
 for k,v in a.items():
  key=k if k in b else re.sub('_(one|other|zero|two|few|many)$','',k)
  if key not in b:continue
  po.append(polib.POEntry(msgctxt=f.name.split('.')[0]+':'+k,msgid=v,msgstr=b[key]))
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
print(len(po))
