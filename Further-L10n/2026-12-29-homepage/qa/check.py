from pathlib import Path
import collections,csv,json,re
p=Path(__file__).resolve().parents[1]
def flat(x,k=''):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,k+'.'+a if k else a)
 elif isinstance(x,str):yield k,x
a=dict(flat(json.loads((p/'upstream/public/locales/en/common.json').read_text())))
b=dict(flat(json.loads((p/'proposed/public/locales/sv/common.json').read_text())))
pat=re.compile(r'\{\{[^}]+\}\}')
issues=[]
if a.keys()!=b.keys():issues.append('keys')
for k,v in a.items():
 if collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(b.get(k,''))):issues.append(k)
with (p/'qa/source-target.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','Swedish']);w.writerows((k,v,b.get(k,'')) for k,v in a.items())
(p/'qa/format.json').write_text(json.dumps({'entries':len(a),'issues':issues},indent=2)+'\n')
(p/'qa/sv.txt').write_text('\n'.join(b.values())+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(p/'qa/catalog.po').write_text(header+'\n\n'.join('msgctxt '+q(k)+'\nmsgid '+q(v)+'\nmsgstr '+q(b[k]) for k,v in a.items())+'\n')
print(len(a),'entries',len(issues),'issues')
