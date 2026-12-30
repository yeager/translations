import re
def wrap_lines(s,n):
 words=s.split()
 assert len(words)>=n
 out=[]
 for i in range(n-1):
  size=(len(words)+n-i-1)//(n-i)
  out.append(' '.join(words[:size]));words=words[size:]
 return '\n'.join(out+[' '.join(words)])
def reflow(source,target):
 a=source.split('\n\n'); b=target.split('\n\n')
 assert len(a)==len(b)
 result=[]
 for en,sv in zip(a,b):
  if en.startswith('- '):
   eb=re.split(r'(?=^- )',en,flags=re.M)
   sb=re.split(r'(?=^- )',sv,flags=re.M)
   eb=[x for x in eb if x];sb=[x for x in sb if x]
   assert len(eb)==len(sb)
   result.append('\n'.join(wrap_lines(y,len(x.splitlines())) for x,y in zip(eb,sb)))
  else:result.append(wrap_lines(sv,len(en.splitlines())))
 return '\n\n'.join(result)+'\n'
