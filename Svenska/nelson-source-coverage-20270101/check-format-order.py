"""Check order of unnumbered printf conversions and stray model markers."""
from pathlib import Path
import json,re
p=Path(__file__).parent
d=json.loads((p/'translations.json').read_text())
fmt=re.compile(r"%(?:\d+\$)?[-+#0']*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[a-zA-Z%]")
artifact=re.compile(r'Z(?=%[a-zA-Z])|%[a-zA-Z]Z|ZXQPH\d+QXZ')
issues=[];checked=0
for k,v in d.items():
 a=fmt.findall(k);b=fmt.findall(v)
 if a and not any('$' in x for x in a+b):
  checked+=1
  if a!=b:issues.append(dict(source=k,target=v,source_format=a,target_format=b))
 if artifact.search(v) and not artifact.search(k):
  issues.append(dict(source=k,target=v,reason='possible model artifact'))
(p/'format-order-check.json').write_text(json.dumps(dict(checked=checked,issues=issues),ensure_ascii=False,indent=2)+'\n')
print(f'{checked} format sequences checked, {len(issues)} issues')
raise SystemExit(bool(issues))
