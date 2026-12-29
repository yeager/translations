from pathlib import Path
import csv,yaml,json,sys,collections,re
p=Path(__file__).resolve().parents[1]
name=sys.argv[1]
fix=json.loads((p/'review-scripts'/name).read_text())
with (p/'qa/main-draft-review.tsv').open() as h:rows=list(csv.DictReader(h,delimiter='\t'))
d=yaml.safe_load((p/'main-draft/sv.yml').read_text())
pat=re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}|%[-\d.]*[a-zA-Z%]')
assert set(fix)<=set(r['key'] for r in rows)
for r in rows:
 if r['key'] not in fix:continue
 val=fix[r['key']]
 assert collections.Counter(pat.findall(r['English']))==collections.Counter(pat.findall(val)),r['key']
 cur=d['sv']
 for k in r['key'].split('.')[:-1]:cur=cur[int(k)] if isinstance(cur,list) else cur[k]
 k=r['key'].split('.')[-1]
 if isinstance(cur,list):cur[int(k)]=val
 else:cur[k]=val
 r['Swedish draft']=val;r['origin']='Contextual correction';r['review']='context reviewed'
(p/'main-draft/sv.yml').write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
print('reviewed',len(fix))
