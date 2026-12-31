"""Preserve upstream data and reapply unchanged-source Swedish translations."""
from pathlib import Path
import re,xml.etree.ElementTree as ET,json,difflib
r=Path(__file__).parent
def parse(s):
 m=list(re.finditer(r'^\[([^\]\n]+)\]\n',s,re.M))
 return {x[1]:s[x.start():m[i+1].start() if i+1<len(m) else len(s)] for i,x in enumerate(m)}
def field(b,k):
 return next((l[len(k)+3:] for l in b.splitlines() if l.startswith(k+' = ')),None)
def without_sv(b):return re.sub(r'^sv = .*\n','',b,flags=re.M)
a,o,u=[parse((r/'0'/n).read_text()) for n in ('ancestor','ours','upstream')]
changed=[k for k in o if o[k]!=a.get(k)]
assert len(changed)==88
rows=[]
for k in changed:
 assert k in a and k in u and without_sv(o[k])==without_sv(a[k]),k
 assert field(a[k],'en')==field(u[k],'en'),k
 before,after=field(a[k],'sv'),field(o[k],'sv')
 assert after is not None and field(u[k],'sv') in (before,after),k
 if field(u[k],'sv')!=after:
  if field(u[k],'sv') is not None:
   u[k]=re.sub(r'^sv = .*\n','sv = '+after+'\n',u[k],flags=re.M)
  else:
   line='en = '+field(u[k],'en')+'\n'
   assert u[k].count(line)==1,k
   u[k]=u[k].replace(line,line+'sv = '+after+'\n',1)
 rows.append({'key':k,'source':field(u[k],'en'),'swedish':after})
# Preserve all text outside the named blocks, including the file header.
original=(r/'0/upstream').read_text()
first=re.search(r'^\[[^\]\n]+\]\n',original,re.M).start()
resolved=original[:first]+''.join(u.values())
(r/'resolved-strings.txt').write_text(resolved)
ts=(r/'1/merged').read_bytes()
root=ET.fromstring(ts)
messages={m.attrib.get('id'):m for m in root.iter('message')}
assert all(k in messages for k in changed)
mismatch=[]
for row in rows:
 m=messages[row['key']]
 tr=m.findtext('translation') or ''
 def qt(s):
  i=iter(range(1,100))
  return re.sub(r'%@',lambda _: '%'+str(next(i)),s)
 if tr!=qt(row['swedish']):mismatch.append(row['key'])
assert not mismatch,mismatch
(r/'resolved.ts').write_bytes(ts)
(r/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Verified',len(rows),'Swedish entries against unchanged upstream English and Qt translations')
