#!/usr/bin/env python3
from pathlib import Path
import collections,csv,json,re,subprocess,yaml
root=Path(__file__).resolve().parents[1]
out=root/'qa'
pat=re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}|%[-\d.]*[a-zA-Z%]')
def flat(x,k=()):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,k+(a,))
 elif isinstance(x,list):
  for a,b in enumerate(x): yield from flat(b,k+(a,))
 else: yield k,str(x)
issues=[];rows=[]
for f in sorted((root/'upstream/config/locales').glob('*.en.yml')):
 a=dict(flat(yaml.safe_load(f.read_text())['en']))
 b=dict(flat(yaml.safe_load((root/'proposed/config/locales'/f.name.replace('.en.','.sv.')).read_text())['sv']))
 if a.keys()!=b.keys(): issues.append([f.name,'key mismatch'])
 for k,v in a.items():
  t=b.get(k,'')
  if collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(t)): issues.append([f.name,'.'.join(map(str,k)),'placeholder'])
  if not t: issues.append([f.name,'.'.join(map(str,k)),'empty'])
  rows.append([f.name,'.'.join(map(str,k)),v,t])
with (out/'source-target.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['file','key','English','Swedish']);w.writerows(rows)
(out/'format.json').write_text(json.dumps({'entries':len(rows),'issues':issues},ensure_ascii=False,indent=2)+'\n')
(out/'sv.txt').write_text('\n'.join(r[3] for r in rows)+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(out/'catalog.po').write_text(header+'\n\n'.join('msgctxt '+q(r[0]+':'+r[1])+'\nmsgid '+q(r[2])+'\nmsgstr '+q(r[3]) for r in rows)+'\n')
print(len(rows),'entries;',len(issues),'format issues')
