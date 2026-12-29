from pathlib import Path
import collections,csv,json,re
p=Path(__file__).resolve().parents[1]
pat=re.compile(r'\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}')
def flat(x,k=''):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,k+'.'+a if k else a)
 elif isinstance(x,str): yield k,x
tags=re.compile(r'</?(?:\d+|[A-Za-z][A-Za-z\d]*)\s*/?>')
issues=[];rows=[]
for area,src,dst in [('web','apps/web/lib/i18n/locales/en/translation.json','apps/web/lib/i18n/locales/sv/translation.json'),('mobile','apps/mobile/lib/i18n/locales/en.json','apps/mobile/lib/i18n/locales/sv.json')]:
 a=dict(flat(json.loads((p/'upstream'/src).read_text())))
 b=dict(flat(json.loads((p/'proposed'/dst).read_text())))
 if a.keys()!=b.keys(): issues.append([area,'keys'])
 for k,v in a.items():
  t=b.get(k,'')
  if collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(t)):issues.append([area,k,'placeholder'])
  if collections.Counter(tags.findall(v))!=collections.Counter(tags.findall(t)):issues.append([area,k,'markup'])
  if not t:issues.append([area,k,'empty'])
  rows.append([area,k,v,t])
 with (p/'qa'/('lint-'+area+'-en.json')).open('w') as h: json.dump(a,h,ensure_ascii=False,indent=2);h.write('\n')
 with (p/'qa'/('lint-'+area+'-sv.json')).open('w') as h: json.dump(b,h,ensure_ascii=False,indent=2);h.write('\n')
with (p/'qa/source-target.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['area','key','English','Swedish']);w.writerows(rows)
(p/'qa/format.json').write_text(json.dumps({'entries':len(rows),'issues':issues},indent=2)+'\n')
(p/'qa/sv.txt').write_text('\n'.join(r[3] for r in rows)+'\n')
q=lambda s:json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n\n'
(p/'qa/catalog.po').write_text(header+'\n\n'.join('msgctxt '+q(r[0]+':'+r[1])+'\nmsgid '+q(r[2])+'\nmsgstr '+q(r[3]) for r in rows)+'\n')
print(len(rows),'entries;',len(issues),'issues')

if issues: raise SystemExit(1)
