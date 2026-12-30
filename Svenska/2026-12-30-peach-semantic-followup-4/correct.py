from pathlib import Path
import json,re
p=Path(__file__).parent
rows=json.loads((p/'inputs/delta.json').read_text())
texts=json.loads((p/'texts.json').read_text())
def wrap(s,n):
 words=re.findall(r"`[^`]*`[^\s`]*|\S+",s); assert len(words)>=n,(s,n)
 out=[]
 for i in range(n-1):
  size=(len(words)+n-i-1)//(n-i);out.append(' '.join(words[:size]));words=words[size:]
 return '\n'.join(out+[' '.join(words)])
def groups(s,pattern):
 return [x for x in re.split(pattern,s,flags=re.M) if x]
def reflow(en,sv):
 a=en.rstrip('\n').split('\n\n');b=sv.rstrip('\n').split('\n\n');assert len(a)==len(b)
 out=[]
 for x,y in zip(a,b):
  if x.startswith('    ') and '→' not in x:
   out.append(x)
  elif '→' in x:
   aa=groups(x,r'(?=^\s*→ )');bb=groups(y,r'(?=^\s*→ )');assert len(aa)==len(bb)
   out.append('\n'.join(('    ' if i==0 else '      → ')+wrap(t.strip().removeprefix('→').strip(),len(s.strip().splitlines())) .replace('\n','\n        ') for i,(s,t) in enumerate(zip(aa,bb))))
  elif x.startswith('Three outputs:'):
   aa=groups(x,r'(?=^  [123]\) )');bb=groups(y,r'(?=^  [123]\) )')
   # Keep numbered list structure with original line counts.
   assert len(aa)==len(bb),(aa,bb)
   out.append('\n'.join(wrap(t,len(s.splitlines())).replace('\n','\n     ') for s,t in zip(aa,bb)))
  elif x.startswith('Verdicts:'):
   pat=r'(?=^    (?:ok|held|conflict|ambiguous|missed|fan-account)\s)'
   aa=groups(x,pat);bb=groups(y,pat);assert len(aa)==len(bb)
   out.append(bb[0].strip()+'\n'+'\n'.join('    '+wrap(t.strip(),len(s.strip().splitlines())).replace('\n','\n                  ') for s,t in zip(aa[1:],bb[1:])))
  else:out.append(wrap(y,len(x.splitlines())))
 return '\n\n'.join(out)+'\n'
changes=[]
for r in rows:
 key=r['component']+'.'+r['key']
 if key in texts:
  after=reflow(r['source_english'],texts[key])
  changes.append(dict(component=r['component'],key=r['key'],source=r['source_english'],before=r['after'],after=after))
  r['after']=after
assert len(changes)==len(texts)
(p/'inputs/delta.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
