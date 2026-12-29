"""Conservative ICU argument structure comparison for Meadowboard messages."""
import re
def structure(s):
 pos=0
 def skipspace():
  nonlocal pos
  while pos<len(s) and s[pos].isspace():pos+=1
 def word(stop):
  nonlocal pos
  start=pos
  while pos<len(s) and s[pos] not in stop:pos+=1
  return s[start:pos].strip()
 def message(nested=False):
  nonlocal pos
  nodes=[];hashes=0
  while pos<len(s):
   c=s[pos]
   if c=='}':
    if not nested:raise ValueError('unexpected closing brace')
    pos+=1;return tuple(sorted(nodes)),hashes
   if c=="'" and pos+1<len(s) and s[pos+1] in "{}#'":
    if s[pos+1]=="'":pos+=2;continue
    pos+=2
    while pos<len(s):
     if s[pos]=="'":
      if pos+1<len(s) and s[pos+1]=="'":pos+=2;continue
      pos+=1;break
     pos+=1
    continue
   if c=='#':hashes+=1;pos+=1;continue
   if c!='{':pos+=1;continue
   pos+=1;name=word(',}')
   if not re.fullmatch(r'[A-Za-z_][\w.]*|\d+',name):raise ValueError('bad argument '+name)
   if pos>=len(s):raise ValueError('unclosed argument')
   if s[pos]=='}':pos+=1;nodes.append((name,'',''));continue
   pos+=1;kind=word(',}')
   if pos>=len(s):raise ValueError('unclosed type')
   if kind not in ('plural','select','selectordinal'):
    style=''
    if s[pos]==',':
     pos+=1;style=word('}')
    if pos>=len(s) or s[pos]!='}':raise ValueError('bad format')
    pos+=1;nodes.append((name,kind,style));continue
   if s[pos]!=',':raise ValueError('missing options')
   pos+=1;opts=[]
   while True:
    skipspace()
    if pos>=len(s):raise ValueError('unclosed options')
    if s[pos]=='}':pos+=1;break
    selector=word('{ }\t\n')
    skipspace()
    if not selector or pos>=len(s) or s[pos]!='{':raise ValueError('invalid selector')
    if selector.startswith('offset:'):
     opts.append((selector,()));continue
    pos+=1;opts.append((selector,message(True)))
   if not any(k=='other' for k,v in opts):raise ValueError('missing other')
   if len({k for k,v in opts})!=len(opts):raise ValueError('duplicate selector')
   nodes.append((name,kind,tuple(sorted(opts))))
  if nested:raise ValueError('unclosed message')
  return tuple(sorted(nodes)),hashes
 result=message()
 return result
