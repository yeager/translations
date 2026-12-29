from pathlib import Path
import json,re
p=Path(__file__).parent/'peach-remaining-557'
src=json.loads((p/'dev-index.json').read_text())
d=dict(l.split('|',1) for l in (p/'dev-sv.tsv').read_text().splitlines())
bad=json.loads((p/'dev-deferred.json').read_text())
def protected(s):
 return s.startswith(('    ','\t','- ','* ')) or bool(re.match(r'\d+\.\s',s))
def splitline(s):
 spans=[m.span() for m in re.finditer(r'\x60[^\x60]*\x60',s)]
 spots=[m.start() for m in re.finditer(r' +',s) if m.start()>8 and len(s)-m.end()>8 and not any(a<=m.start()<b for a,b in spans)]
 if not spots:return None
 n=min(spots,key=lambda x:abs(x-len(s)/2));return s[:n].rstrip(),(' '*(len(s)-len(s.lstrip())) if s.startswith(' ') else '')+s[n:].lstrip()
def reflow(s,t):
 sp=s.split('\n\n');tp=t.split('\n\n')
 if len(sp)!=len(tp):return None
 out=[]
 for a,b in zip(sp,tp):
  want=len(a.split('\n'));lines=b.split('\n')
  while len(lines)<want:
   choices=[(len(v),i,splitline(v)) for i,v in enumerate(lines) if not re.search(r'^\s*(python |git |https?://|scripts/)',v)]
   choices=[x for x in choices if x[2]]
   if not choices:return None
   _,i,parts=max(choices);lines[i:i+1]=parts
  while len(lines)>want:
   choices=[(len(lines[i])+len(lines[i+1]),i) for i in range(len(lines)-1) if not protected(lines[i]) and not protected(lines[i+1])]
   if not choices:return None
   _,i=min(choices);lines[i:i+2]=[lines[i].rstrip()+' '+lines[i+1].lstrip()]
  out.append('\n'.join(lines))
 return '\n\n'.join(out)
for i in bad:
 s=src[i]['source'];t=d[str(i)].replace(r'\n','\n');v=reflow(s,t)
 if v is not None and v.count('\n')==s.count('\n'):d[str(i)]=v.replace('\n',r'\n')
 else:print('deferred',i)
(p/'dev-safe.tsv').write_text(''.join(f'{i}|{d[str(i)]}\n' for i in range(len(src))))
