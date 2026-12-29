from pathlib import Path
import collections,csv,json,re
p=Path(__file__).resolve().parents[1]
a=json.loads((p/'upstream/frontend/src/lang/en.json').read_text())
b=json.loads((p/'proposed/frontend/src/lang/sv-SE.json').read_text())
pat=re.compile(r'\{[\w.:-]+\}')
issues=[]
for k,v in a.items():
 if k not in b: issues.append([k,'missing'])
 elif v.count(' | ') != b[k].count(' | '):issues.append([k,'plural forms'])
 elif k!='languageName' and collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(b[k])):issues.append([k,'placeholder'])
if set(b)-set(a):issues.append(['extra keys',sorted(set(b)-set(a))])
with (p/'qa/source-target.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','Swedish']);w.writerows((k,v,b.get(k,'')) for k,v in a.items())
(p/'qa/format.json').write_text(json.dumps({'entries':len(a),'issues':issues},indent=2)+'\n')
(p/'qa/sv.txt').write_text('\n'.join(b.values())+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(p/'qa/catalog.po').write_text(header+'\n\n'.join('msgctxt '+q(k)+'\nmsgid '+q(v)+'\nmsgstr '+q(b[k]) for k,v in a.items())+'\n')
print(len(a),'entries',len(issues),'issues')
