import json,polib,re,collections
from pathlib import Path
r=Path(__file__).parent
def flat(d,p=''):
 for k,v in d.items():
  n=p+'.'+k if p else k
  if isinstance(v,dict):yield from flat(v,n)
  else:yield n,v
a=dict(flat(json.loads((r/'en.json').read_text()))); b=dict(flat(json.loads((r/'sv.json').read_text())))
assert a.keys()==b.keys()
pat=re.compile(r'\{[\w.:-]+\}')
assert all(b[k] and collections.Counter(pat.findall(a[k]))==collections.Counter(pat.findall(b[k])) for k in a)
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for k in a:p.append(polib.POEntry(msgctxt=k,msgid=a[k],msgstr=b[k]))
p.save(str(r/'qa/catalog.po'));(r/'qa/text.txt').write_text('\n'.join(b.values()))
print('Verified',len(a),'keys and placeholders')
