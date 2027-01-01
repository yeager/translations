from pathlib import Path
import json,re
p=Path(__file__).parent
tr=json.loads((p/'translations.json').read_text())
over=json.loads((p/'reviewed-overrides.json').read_text())
pairs={
 'karaktär rad vektorer':'radvektorer med tecken',
 'karaktär rad vektor':'radvektor med tecken',
 'karaktärsvektorer':'teckenvektorer',
 'karaktärsvektor':'teckenvektor',
 'karaktär vektorer':'teckenvektorer',
 'karaktär vektor':'teckenvektor',
 'karaktärsarrayer':'teckenarrayer',
 'karaktärsarray':'teckenarray',
 'karaktär array':'teckenarray',
 'karaktärskategori':'teckenkategori',
 'kontrollkaraktärer':'kontrolltecken',
 'nullkaraktärer':'nulltecken',
}
def sub(s,old,new):
 return re.sub(re.escape(old),lambda m:new[0].upper()+new[1:] if m[0][0].isupper() else new,s,flags=re.I)
rows=[];left=[]
for k,v in tr.items():
 if not re.search('karaktär',v,re.I) or not re.search(r'character|\bchar\b',k,re.I):continue
 out=v
 for old,new in pairs.items():out=sub(out,old,new)
 if re.search('karaktär',out,re.I):
  left.append((k,out));continue
 if out!=v:
  rows.append({'source':k,'before':v,'after':out});over[k]=out
(p/'character-review.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'reviewed-overrides.json').write_text(json.dumps(over,ensure_ascii=False,indent=2)+'\n')
print('Updated',len(rows),'remaining',len(left))
for k,v in left:print(k[:80].replace('\n',' '),'|',v[:100].replace('\n',' '))
