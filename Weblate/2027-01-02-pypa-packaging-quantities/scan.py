import polib,re,json
from collections import Counter
from pathlib import Path
p=polib.pofile('original.po')
num=re.compile(r'(?<![\w/])\d+(?:\.\d+)*(?![\w/])')
neg_en=re.compile(r'\b(?:not|never|cannot|mustn.t|doesn.t|don.t|without|no longer)\b',re.I)
neg_sv=re.compile(r'\b(?:inte|aldrig|kan inte|utan|ingen|inget|inga|ej|omöjlig\w|omöjligt)\b',re.I)
out=[]
for i,e in enumerate(p):
 if not e.msgstr or e.obsolete:continue
 a,b=e.msgid,e.msgstr
 # Remove markup, URLs, code literals and version identifiers before comparing prose numbers.
 clean=lambda s:re.sub(r'``.*?``|https?://\S+|:[\w:-]+:`[^`]*`', '',s)
 x,y=clean(a),clean(b)
 reasons=[]
 if Counter(num.findall(x))!=Counter(num.findall(y)):reasons.append('numbers')
 if bool(neg_en.search(x))!=bool(neg_sv.search(y)):reasons.append('negation')
 if reasons:out.append({'index':i,'reasons':reasons,'source':a,'target':b})
Path('findings.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('entries',len(p),'candidates',len(out),Counter(r for x in out for r in x['reasons']))
