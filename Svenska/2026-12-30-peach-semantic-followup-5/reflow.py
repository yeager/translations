import re
def wrap(s,n):
 words=re.findall(r"`[^`]*`[^\s`]*|\S+",s)
 assert len(words)>=n
 out=[]
 for i in range(n-1):
  size=(len(words)+n-i-1)//(n-i);out.append(' '.join(words[:size]));words=words[size:]
 return '\n'.join(out+[' '.join(words)])
def reflow(en,sv):
 a=en.rstrip('\n').split('\n\n');b=sv.rstrip('\n').split('\n\n');assert len(a)==len(b)
 out=[]
 for x,y in zip(a,b):
  if x.startswith('    '):out.append(y)
  elif x.startswith('- ') or x.startswith('1. '):
   pattern=r'(?=^- )' if x.startswith('- ') else r'(?=^[1-4]\. )'
   aa=[s for s in re.split(pattern,x,flags=re.M) if s];bb=[s for s in re.split(pattern,y,flags=re.M) if s]
   assert len(aa)==len(bb)
   out.append('\n'.join(wrap(t,len(s.splitlines())).replace('\n','\n   ' if x.startswith('1. ') else '\n  ') for s,t in zip(aa,bb)))
  else:out.append(wrap(y,len(x.splitlines())))
 return '\n\n'.join(out)+'\n'
