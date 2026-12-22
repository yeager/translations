import json,hashlib,re
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'batch-0033-candidates.json').read_text())['results']
tr=json.loads((p/'reviewed-delta-0033.json').read_text())
issues=[]
vars=lambda z:sorted(set(re.findall(r'\{([A-Za-z_][\w.]*)\}',z)))
plural=lambda z: sorted(set(re.findall(r'\b(zero|one|two|few|many|other)\s*\{',z))) if re.search(r'\{\s*\w+\s*,\s*plural\s*,',z) else []
for x in rows:
 c=x['context'];s=x['source'][0];t=tr[c]
 if vars(s)!=vars(t):issues.append({'context':c,'check':'variables','source':vars(s),'target':vars(t)})
 if plural(s)!=plural(t):issues.append({'context':c,'check':'plural categories','source':plural(s),'target':plural(t)})
 for pat,n in [(r'<[^>]+>','markup'),(r'https?://\S+','URL'),(r'&(?=\w)','accelerator')]:
  if re.findall(pat,s)!=re.findall(pat,t):issues.append({'context':c,'check':n})
 if s.count('%')!=t.count('%'):issues.append({'context':c,'check':'percent'})
 if s.count('\n')!=t.count('\n'):issues.append({'context':c,'check':'newlines'})
 if (bool(s[:1].isspace()),bool(s[-1:].isspace()))!=(bool(t[:1].isspace()),bool(t[-1:].isspace())):issues.append({'context':c,'check':'boundary whitespace'})
w=json.loads((p/'sv-working-after-0033.json').read_text()); flat=[]
def visit(d):
 for v in d.values():
  if isinstance(v,dict):visit(v)
  else:flat.append(v)
visit(w)
r={'source_leaves':3656,'target_leaves':len(flat),'nonempty_translations':sum(bool(x) for x in flat),'batch_rows':len(rows),'issues':issues,'working_sha256':hashlib.sha256((p/'sv-working-after-0033.json').read_bytes()).hexdigest()}
(p/'format-audit-0033.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(r,ensure_ascii=False))
