import json,sys
from pathlib import Path
p=Path(sys.argv[1]);d={}
for line in (p/'translations.txt').read_text().splitlines():
 k,v=line.split('|',1)
 d[k]=dict(zip(('one','other'),v[1:].split('|',1))) if v.startswith('@') else v
(p/'translations.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
