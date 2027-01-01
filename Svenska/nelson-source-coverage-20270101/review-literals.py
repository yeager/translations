from pathlib import Path
import json,re,collections
p=Path(__file__).parent
tr=json.loads((p/'translations.json').read_text())
srcq=re.compile(r"'([A-Za-z][A-Za-z0-9_./-]*)'")
dstq=re.compile(r"""["'”]([^"'”\n]+)["'”]""")
known=set('auto none on off default true false first last error single double normal text all local global linear nearest yes no'.split())
rows=[]
for k,v in tr.items():
 a=srcq.findall(k);matches=list(dstq.finditer(v))
 if not a or not known.intersection(a) or len(a)!=len(matches):continue
 if all(m.group(1)==s for m,s in zip(matches,a)):continue
 # Preserve literal option values in the source order.
 out=v
 for m,s in reversed(list(zip(matches,a))):out=out[:m.start()]+"'"+s+"'"+out[m.end():]
 rows.append({'source':k,'before':v,'after':out})
(p/'literal-review.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Restored literal candidates',len(rows))
for x in rows[:8]:print(x['after'][:130])
