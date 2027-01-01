"""Check exact numeric expressions that may be interpreted as code."""
from pathlib import Path
import json,re
p=Path(__file__).parent
d=json.loads((p/'translations.json').read_text())
pattern=re.compile(r'\[[\d. ,:+\-]+\]|\([\d. ,:+\-]+\)|\d+\^\d+')
issues=[]
checked=0
for source,target in d.items():
 for literal in pattern.findall(source):
  checked+=1
  if literal not in target:issues.append(dict(source=source,literal=literal,target=target))
(p/'numeric-literal-check.json').write_text(json.dumps(dict(checked=checked,issues=issues),ensure_ascii=False,indent=2)+'\n')
print(f'{checked} numeric expressions checked, {len(issues)} differences')
raise SystemExit(bool(issues))
