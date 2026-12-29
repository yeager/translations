from pathlib import Path
import collections,csv,json,re,yaml
p=Path(__file__).resolve().parents[1]
def flat(x,k=()):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,k+(a,))
 elif isinstance(x,list):
  for i,b in enumerate(x):yield from flat(b,k+(i,))
 elif isinstance(x,str):yield '.'.join(map(str,k)),x
a=dict(flat(yaml.safe_load((p/'upstream/config/locales/en.yml').read_text())['en']))
b=dict(flat(yaml.safe_load((p/'main-draft/sv.yml').read_text())['sv']))
pat=re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}|%[-\d.]*[a-zA-Z%]')
issues=[]
if a.keys()!=b.keys():issues.append('key mismatch')
for k,v in a.items():
 if collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(b.get(k,''))):issues.append(k)
for lang,values in [('en',a),('sv',b)]:
 (p/'qa'/('main-lint-'+lang+'.json')).write_text(json.dumps(values,ensure_ascii=False,indent=2)+'\n')
(p/'qa/main-format.json').write_text(json.dumps({'entries':len(a),'issues':issues},ensure_ascii=False,indent=2)+'\n')
(p/'qa/main-sv.txt').write_text('\n'.join(b.values())+'\n')
print(len(a),'entries',len(issues),'format issues')
