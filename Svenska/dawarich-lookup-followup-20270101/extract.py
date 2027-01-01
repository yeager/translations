from pathlib import Path
import re,json,sys
repo=Path(sys.argv[1])
out={}
for f in (repo/'app').rglob('*'):
 if f.suffix not in ('.rb','.erb'):continue
 s=f.read_text()
 for m in re.finditer(r"(?<![\w.])(?:I18n\.)?t\(\s*['\"]([a-z][\w.]+)['\"]",s):
  k=m[1]
  if '.' in k:out.setdefault(k,[]).append(f'{f.relative_to(repo)}:{s.count(chr(10),0,m.start())+1}')
(Path(__file__).parent/'references.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(len(out),'literal references')
