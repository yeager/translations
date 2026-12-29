import polib,re,json
files=['abstract-results-complete-local.po','darktable-context-418.po','helixscreen-reviewed-440.po','libreget-weblate-443.po','meadow-context-433.po','openhangar-weblate-441.po','pokemon-context-436.po','rotorflight-format-checked-fuzzy.po']
neg_en=re.compile(r"\b(?:not|never|cannot|can't|doesn't|don't|without|no|unable)\b",re.I)
neg_sv=re.compile(r"\b(?:inte|aldrig|utan|ingen|inget|inga|omöjlig\w*|saknar|varken|ej|omöjligt)\b",re.I)
nums=re.compile(r'(?<![\w%])\d+(?:[.,]\d+)?(?!\w)')
out=[]
for f in files:
 p=polib.pofile(f)
 for e in p:
  if not e.msgid or not e.msgstr:continue
  a,b=e.msgid,e.msgstr
  reasons=[]
  if neg_en.search(a) and not neg_sv.search(b):reasons.append('negation')
  na=sorted(x.replace(',','.') for x in nums.findall(a));nb=sorted(x.replace(',','.') for x in nums.findall(b))
  if na!=nb and na:reasons.append('numbers')
  if reasons:out.append({'file':f,'context':e.msgctxt,'source':a,'target':b,'reasons':reasons})
json.dump(out,open('semantic-risk-447.json','w'),ensure_ascii=False,indent=2)
from collections import Counter
print(len(out),Counter(x['file'] for x in out),Counter(r for x in out for r in x['reasons']))
