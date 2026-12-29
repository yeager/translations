from pathlib import Path
import yaml,csv,collections,re
p=Path(__file__).resolve().parents[1]
if not (p/'main-draft').exists():p=Path(__file__).resolve().parents[1]
with (p/'qa/main-draft-review.tsv').open() as h: rows=list(csv.DictReader(h,delimiter='\t'))
with (p/'qa/source-target.tsv').open() as h: extra=list(csv.DictReader(h,delimiter='\t'))
c=collections.defaultdict(set)
for r in extra:c[r['English']].add(r['Swedish'])
manual={'English':'Svenska','Off':'Av','On':'På','Hi':'Hej','Mon':'mån','Tue':'tis','Wed':'ons','Thu':'tor','Fri':'fre','Sat':'lör','Sun':'sön','JOURNEY TIMELINE':'RESEKRONOLOGI','Privacy Protection':'Integritetsskydd','Top locations':'Vanligaste platser','IT':'IT'}
d=yaml.safe_load((p/'main-draft/sv.yml').read_text())
count=0
for r in rows:
 s=r['English'];t=r['Swedish draft'];origin=None
 if s in manual:t=manual[s];origin='Contextual correction'
 elif s in c and len(c[s])==1 and len(s)<80 and r['review']!='context reviewed':
  t=next(iter(c[s]));origin='Related Dawarich catalog, context pending'
 else:
  words=t.split(); changed=True
  while changed:
   changed=False
   for n in range(min(8,len(words)//2),0,-1):
    for i in range(len(words)-2*n+1):
     if [w.casefold() for w in words[i:i+n]]==[w.casefold() for w in words[i+n:i+2*n]] and ' '.join(words[i:i+n]).casefold() not in s.casefold():
      del words[i+n:i+2*n];changed=True;break
    if changed:break
  new=' '.join(words)
  if new!=t:t=new;origin='Repetition removed, review pending'
 if origin and t!=r['Swedish draft']:
  cur=d['sv']
  for k in r['key'].split('.')[:-1]:cur=cur[int(k)] if isinstance(cur,list) else cur[k]
  k=r['key'].split('.')[-1]
  if isinstance(cur,list):cur[int(k)]=t
  else:cur[k]=t
  r['Swedish draft']=t;r['origin']=origin
  if origin=='Contextual correction':r['review']='context reviewed'
  count+=1
(p/'main-draft/sv.yml').write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
print('cleaned',count)
