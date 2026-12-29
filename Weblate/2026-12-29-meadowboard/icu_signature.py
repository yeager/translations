"""Extract argument types and selectors from the ICU messages used by Meadowboard."""
import re
from collections import Counter
def signature(text):
 out=Counter()
 def message(i,nested=False):
  while i<len(text):
   if text[i]=='}':
    if nested:return i+1
    raise ValueError(('unexpected closing brace',i,text))
   if text[i]!='{':i+=1;continue
   m=re.match(r'\{\s*([\w.]+)\s*(,|\})',text[i:])
   if not m:raise ValueError(('argument',i,text))
   name=m[1];i+=m.end()
   if m[2]=='}':out[(name,'argument')]+=1;continue
   t=re.match(r'\s*([\w]+)\s*(,|\})',text[i:])
   if not t:raise ValueError(('type',i,text))
   typ=t[1];out[(name,typ)]+=1;i+=t.end()
   if t[2]=='}':continue
   if typ not in ('plural','select','selectordinal'):
    end=text.find('}',i)
    if end<0:raise ValueError(('style',i,text))
    i=end+1;continue
   while True:
    ws=re.match(r'\s*',text[i:]);i+=ws.end()
    if i>=len(text):raise ValueError(('unclosed',i,text))
    if text[i]=='}':i+=1;break
    off=re.match(r'offset:\d+\s*',text[i:])
    if off:i+=off.end();continue
    sel=re.match(r'(=?[\w-]+)\s*\{',text[i:])
    if not sel:raise ValueError(('selector',i,text))
    out[(name,typ,sel[1])]+=1;i=message(i+sel.end(),True)
  if nested:raise ValueError(('unclosed message',i,text))
  return i
 message(0)
 return out
