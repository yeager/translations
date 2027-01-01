from pathlib import Path
import json,re
p=Path(__file__).parent
tr=json.loads((p/'translations.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
rows=[]
def sub(s,old,new):
 return re.sub(re.escape(old),lambda m:new[0].upper()+new[1:] if m[0][0].isupper() else new,s,flags=re.I)
for k,v in tr.items():
 out=v
 if re.search(r'\binput (?:arguments?|arrays?|size)\b',k,re.I):
  for a,b in [('ingångsargument','indataargument'),('ingångsarray','indataarray'),('ingångsarrayer','indataarrayer'),('ingångsstorlek','datastorlek')]:out=sub(out,a,b)
 if re.search(r'\boutput (?:arguments?|arrays?|size)\b',k,re.I):
  for a,b in [('utgångsargument','utdataargument'),('utgångsstorlek','utdatastorlek')]:out=sub(out,a,b)
 if re.search(r'\btable\b',k,re.I) and re.search(r'\bbord|\bbords',out,re.I):
  for a,b in [('ett bord','en tabell'),('bordet','tabellen'),('borden','tabellerna'),('bords','tabell'),('bord','tabell')]:out=sub(out,a,b)
 if out!=v:
  rows.append({'source':k,'before':v,'after':out});o[k]=out
(p/'data-terms-review.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
print('Term updates',len(rows))
for x in rows:
 if re.search(r'\bbord|\bbords',x['before'],re.I):print(x['source'][:65],'|',x['after'][:100])
