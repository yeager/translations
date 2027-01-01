import json
from pathlib import Path
from collections import Counter
r=Path(__file__).parent
def read(p): return [json.loads(l) for l in p.read_text().splitlines()]
report={}
for d in sorted(r.glob('199*')):
 if d.name.startswith('199526'):
  def mapping(rows):
   return {(sid,row[1]):row[2] for row in rows[1:] for sid in [row[0],*row[4:]]}
  b=mapping(read(d/'base'));o=mapping(read(d/'ours'))
  n=read(d/'new'); desired={k:(v,o[k]) for k,v in b.items() if k in o and o[k]!=v}; stats=Counter()
  out=[n[0]]
  for row in n[1:]:
   groups={}
   for sid in [row[0],*row[4:]]:
    pair=desired.get((sid,row[1]))
    target=row[2]
    if pair:
     if target==pair[1]: stats['already']+=1
     elif target==pair[0]: target=pair[1];stats['applied']+=1
     else: stats['conflict']+=1
    groups.setdefault(target,[]).append(sid)
   for target,ids in groups.items(): out.append([ids[0],row[1],target,row[3],*ids[1:]])
  present={(sid,row[1]) for row in n[1:] for sid in [row[0],*row[4:]]}
  stats['missing']=len(desired.keys()-present)
  out[1:]=sorted(out[1:],key=lambda x:x[0])
  (d/'candidate').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in out))
 else:
  b,o,n=[json.loads((d/f).read_text()) for f in ('base','ours','new')]
  stats=Counter()
  for k,entry in b['strings'].items():
   old=entry.get('localizations',{}).get('sv')
   ours=o['strings'].get(k,{}).get('localizations',{}).get('sv')
   if old==ours: continue
   target=n['strings'].get(k,{}).get('localizations',{}).get('sv')
   if k not in n['strings']: stats['missing']+=1
   elif target==ours: stats['already']+=1
   elif target==old:
    n['strings'][k].setdefault('localizations',{})['sv']=ours;stats['applied']+=1
   else: stats['conflict']+=1
  (d/'candidate').write_text(json.dumps(n,ensure_ascii=False,indent=2,separators=(',', ' : '))+'\n')
 report[d.name]=dict(stats)
print(json.dumps(report,indent=2))
