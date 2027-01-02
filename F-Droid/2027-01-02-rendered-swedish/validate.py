from pathlib import Path
import re,collections,json
root=Path(__file__).resolve().parent
src=Path('/tmp/fdroid-website-source-check-20270102')
pat=r'\{\{.*?\}\}|\{%.*?%\}'
def liquid(t):return collections.Counter(re.sub(r'\s+',' ',x) for x in re.findall(pat,t,re.S))
result={}
for section in ['docs','pages','posts']:
 bad=[];files=list((root/'rendered'/('_'+section)/'sv').glob('*.md'))
 for f in files:
  a=(src/('_'+section)/f.name).read_text();b=f.read_text()
  if liquid(a)!=liquid(b) or not b.startswith('---'):bad.append(f.name)
 result[section]={'rendered':len(files),'liquid_or_frontmatter_differences':sorted(bad)}
(root/'validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
assert all(not x['liquid_or_frontmatter_differences'] for x in result.values())
