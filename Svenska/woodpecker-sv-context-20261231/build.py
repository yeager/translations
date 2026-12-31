import json,re,polib,collections
from pathlib import Path
en=json.loads(Path('en.json').read_text())
sv=json.loads(Path('sv-baseline.json').read_text())
updates={
 'repo.pipeline.status.declined':'avvisad',
 'repo.pipeline.status.skipped':'överhoppad',
 'repo.pipeline.protected.approve':'Godkänn',
 'secrets.plugins.desc':'Lista över de containeravbildningar för insticksmoduler som får använda hemligheten. Lämna listan tom för att tillåta alla insticksmoduler och vanliga steg.'
}
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
def put(d,k,v):
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 d[parts[-1]]=v
changes=[]
for k,v in updates.items():
 old=get(sv,k);src=get(en,k)
 assert old!=v
 changes.append(dict(key=k,en=src,before=old,after=v))
 put(sv,k,v)
def flat(d,p=''):
 for k,v in d.items():
  key=p+'.'+k if p else k
  if isinstance(v,dict):yield from flat(v,key)
  else:yield key,v
a=dict(flat(en));b=dict(flat(sv))
assert a.keys()==b.keys()
p=polib.POFile()
p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for k,src in a.items():
 assert collections.Counter(re.findall(r'\{[\w.:-]+\}',src))==collections.Counter(re.findall(r'\{[\w.:-]+\}',b[k])),k
 p.append(polib.POEntry(msgctxt=k,msgid=src,msgstr=b[k]))
p.save('catalog.po')
Path('sv.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
Path('changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(b.values())+'\n')
print(len(a),'messages,',len(changes),'changes')
