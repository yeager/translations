from pathlib import Path
import json
w=Path('omlx-merge-work-20261231')
M=object()
for i in [1,5]:
 a,b,c=[json.loads((w/str(i)/n).read_text()) for n in ['ancestor','ours','upstream']]
 conflicts=[]
 def merge(a,b,c,p):
  if c is M and a is not M: return M
  if b==a:return c
  if c==a or b==c:return b
  if isinstance(b,dict) and isinstance(c,dict) and (isinstance(a,dict) or a is M):
   if a is M:a={}
   out={}
   for k in dict.fromkeys([*c,*b,*a]):
    v=merge(a.get(k,M),b.get(k,M),c.get(k,M),p+[k])
    if v is not M:out[k]=v
   return out
  conflicts.append((p, str(b)[:100], str(c)[:100]))
  return c
 d=merge(a,b,c,[])
 print(i,'conflicts',len(conflicts),conflicts[:8])
 if not conflicts:
  raw=json.dumps(d,ensure_ascii=False,indent=2,separators=(',', ' : '))+'\n'
  (w/str(i)/'resolved.json').write_text(raw)
  orig=(w/str(i)/'upstream').read_text()
  ser=json.dumps(c,ensure_ascii=False,indent=2,separators=(',', ' : '))+'\n'
  print('format',repr(orig[:30]),repr(ser[:30]),orig==ser)
