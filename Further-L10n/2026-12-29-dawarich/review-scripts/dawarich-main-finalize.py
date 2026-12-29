from pathlib import Path
import yaml,csv,collections,re
p=Path(__file__).resolve().parents[1]
if not (p/'main-draft').exists():p=Path(__file__).resolve().parents[1]
with (p/'qa/main-draft-review.tsv').open() as h: rows=list(csv.DictReader(h,delimiter='\t'))
d=yaml.safe_load((p/'main-draft/sv.yml').read_text())
fix={'Rome':'Rom','Manual':'Manuell','General':'Allmänt','Apple':'Apple','Center':'Mitten','Social':'Socialt','full':'fullt','AM':'fm','Hi %{email},':'Hej %{email},','Point %{current} of %{total}':'Punkt %{current} av %{total}','Delete %{count} Point':'Radera %{count} punkt','%{count} meters':'%{count} meter','%{count} visit':'%{count} besök','%{count} visits':'%{count} besök','%{count} min':'%{count} min','%{value} m':'%{value} m','%{value} km':'%{value} km','%{value} min':'%{value} min','%{days}d %{hours}h':'%{days}d %{hours}h',' km':' km'}
for r in rows:
 s=r['English'];t=r['Swedish draft'];new=fix.get(s)
 if new is None and re.fullmatch(r'%\{\w+\}(?:d|h|m|min|km| ?m| ?km| ?min)',s):new=s
 if new is None:
  words=t.split();sw=s.casefold().split();change=True
  while change:
   change=False
   for n in range(min(8,len(words)//2),0,-1):
    for i in range(len(words)-2*n+1):
     seq=[v.casefold() for v in words[i:i+n]]
     if seq==[v.casefold() for v in words[i+n:i+2*n]] and sw.count(seq[0])<2:
      del words[i+n:i+2*n];change=True;break
    if change:break
  new=' '.join(words)
 if new==t:continue
 cur=d['sv']
 for k in r['key'].split('.')[:-1]:cur=cur[int(k)] if isinstance(cur,list) else cur[k]
 k=r['key'].split('.')[-1]
 if isinstance(cur,list):cur[int(k)]=new
 else:cur[k]=new
 r['Swedish draft']=new
 if s in fix:r['origin']='Contextual correction';r['review']='context reviewed'
 else:r['origin']='Repetition removed, review pending'
(p/'main-draft/sv.yml').write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
print('reviewed',sum(r['review']=='context reviewed' for r in rows))
