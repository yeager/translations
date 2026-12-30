import json,re,collections
from pathlib import Path
p=Path(__file__).parent
rows=json.load(open(p.parent/'peach-semantic-second-pass-20261230/delta-reviewed.json'))
def vars(s):return collections.Counter(re.findall(r'\{\{\s*([^},\s]+)',s))
def flags(s):return collections.Counter(re.findall(r'(?<![\w-])--[a-z][a-z0-9-]*',s))
def nums(s):return collections.Counter(re.findall(r'(?<![\w])\d+(?:\.\d+)?',s.replace(',','.')))
issues=[]
for r in rows:
 s=r['source_english'];t=r['after']
 v=vars(s)-vars(t);f=flags(s)-flags(t);n=nums(s)-nums(t)
 if v or f or n:issues.append(dict(component=r['component'],key=r['key'],source=s,swedish=t,missing_vars=dict(v),missing_flags=dict(f),missing_numbers=dict(n)))
(p/'candidates.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('Granskade',len(rows),'kandidater',len(issues))
for i,r in enumerate(issues[:65]):print(i,r['component'],r['key'],r['missing_vars'],r['missing_flags'],r['missing_numbers'],'|',r['source'][:105],'|',r['swedish'][:105])
