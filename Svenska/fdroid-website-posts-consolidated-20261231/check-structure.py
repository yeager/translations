import re,json,collections
from pathlib import Path
p=re.compile(r'https?://[^\s)>"]+|{%.*?%}')
issues=[]
for r in json.loads(Path('changes.json').read_text()):
 a,b=(collections.Counter(p.findall(r[k])) for k in ('source','after'))
 if a!=b:issues.append(dict(index=r['index'],missing=list((a-b).elements()),extra=list((b-a).elements())))
Path('structure.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
assert not issues,issues
