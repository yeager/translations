from pathlib import Path
import json,re
p=Path(__file__).parent
tr=json.loads((p/'translations.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
math=re.compile(r'\breal(?:-valued)?[ ,]+(?:(?:positive|finite|nonnegative|numeric|numerical|scalar|double|single|integer|full|sparse|2-D|3-D)\b[ ,]*)*(?:scalar|vector|matrix|matrices|array|arrays|values?|numbers?|coordinates?|integers?|data|parameters?|positive|finite|numeric|double|single|nonnegative)\b',re.I)
forms={'verkliga':'reella','verkligt':'reellt','verklig':'reell','riktiga':'reella','riktigt':'reellt','riktig':'reell','skalärare':'skalär','skalarer':'skalärer'}
def sub(s,old,new):
 return re.sub(r'\b'+old+r'\b',lambda m:new[0].upper()+new[1:] if m[0][0].isupper() else new,s,flags=re.I)
rows=[]
for k,v in tr.items():
 if not math.search(k):continue
 out=v
 for a,b in forms.items():out=sub(out,a,b)
 if out!=v:
  rows.append({'source':k,'before':v,'after':out});o[k]=out
(p/'real-review.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
print('Updated',len(rows))
for x in rows[:25]:print(x['after'][:95].replace('\n',' '))
