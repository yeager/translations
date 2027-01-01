from pathlib import Path
import collections,json,re
root=Path(__file__).parent.parent/'nelson-source-coverage-20270101'
p=re.compile(r"%(?:\d+\$)?[-+#0']*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[a-zA-Z%]|%\d+|\{[^{}]*\}|https?://[^\s]+|<[^<>]+>|\\[nrt]|\n|\t")
def tokens(s):
 return collections.Counter(m.group() for m in p.finditer(s) if not (m.group().startswith('% ') and m.start()>0 and s[m.start()-1].isdigit()))
issues=[];count=0
for f in root.glob('*en_US.json'):
 a=json.loads(f.read_text());b=json.loads((root/f.name.replace('en_US','sv_SE')).read_text())
 assert a.keys()==b.keys()
 for k,v in a.items():
  count+=1
  if tokens(v or k)!=tokens(b[k]):issues.append(k)
report={'entries':count,'issues':issues}
Path('structure-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
assert not issues
