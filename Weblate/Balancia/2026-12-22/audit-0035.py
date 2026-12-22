import json,hashlib,re
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'batch-0035-candidates.json').read_text())['results'];tr=json.loads((p/'reviewed-delta-0035.json').read_text());issues=[]
# Parse ICU blocks recursively so branch text such as {Percentages} is not mistaken for a runtime variable.
def match_close(s,start):
 depth=0
 for i in range(start,len(s)):
  if s[i]=='{':depth+=1
  elif s[i]=='}':
   depth-=1
   if depth==0:return i
 return -1
def scan(s):
 vars=[]; sels=[]; i=0
 while i<len(s):
  if s[i]!='{': i+=1; continue
  j=match_close(s,i)
  if j<0:break
  content=s[i+1:j]
  m=re.match(r'\s*([A-Za-z_][\w.]*)\s*,\s*(plural|selectordinal|select)\s*,',content)
  if m:
   v,typ=m.groups(); labels=[]; rest=content[m.end():]; k=0
   while k<len(rest):
    bm=re.search(r'\s*(=\d+|[A-Za-z_][\w-]*)\s*\{',rest[k:])
    if not bm:break
    start=k+bm.end()-1; label=bm.group(1); end=match_close(rest,start)
    if end<0:break
    labels.append(label); sv,ss=scan(rest[start+1:end]);vars.extend(sv);sels.extend(ss);k=end+1
   sels.append((v,typ,tuple(sorted(labels))));vars.append(v)
  elif re.fullmatch(r'\s*[A-Za-z_][\w.]*\s*',content):vars.append(content.strip())
  else:
   # Could be a branch body wrapper. Inspect nested expressions/placeholders within it.
   vv,ss=scan(content);vars.extend(vv);sels.extend(ss)
  i=j+1
 return vars,sels
for x in rows:
 c=x['context'];s=x['source'][0];t=tr[c];sv,ss=scan(s);tv,ts=scan(t)
 if sorted(sv)!=sorted(tv):issues.append({'context':c,'check':'variables','source':sorted(sv),'target':sorted(tv)})
 if sorted(ss)!=sorted(ts):issues.append({'context':c,'check':'ICU branches/selectors','source':sorted(ss),'target':sorted(ts)})
 for pat,n in [(r'<[^>]+>','markup'),(r'https?://\S+','URL'),(r'&(?=\w)','accelerator')]:
  if re.findall(pat,s)!=re.findall(pat,t):issues.append({'context':c,'check':n})
 if '%' in s and s.count('%')!=t.count('%'):issues.append({'context':c,'check':'percent'})
 if '%' not in s and '%' in t and c!='addEntry.split.methodTabs.percentage':issues.append({'context':c,'check':'added percent symbol'})
 if s.count('#')!=t.count('#'):issues.append({'context':c,'check':'ICU number markers'})
 if s.count('\n')!=t.count('\n'):issues.append({'context':c,'check':'newlines'})
 if (bool(s[:1].isspace()),bool(s[-1:].isspace()))!=(bool(t[:1].isspace()),bool(t[-1:].isspace())):issues.append({'context':c,'check':'boundary whitespace'})
w=json.loads((p/'sv-working-after-0035.json').read_text());flat=[]
def visit(d):
 for v in d.values():visit(v) if isinstance(v,dict) else flat.append(v)
visit(w)
r={'source_leaves':3656,'target_leaves':len(flat),'nonempty_translations':sum(bool(x) for x in flat),'batch_rows':len(rows),'issues':issues,'accepted_short_label':'addEntry.split.methodTabs.percentage: English “Percentage” uses the compact “%” tab label.','working_sha256':hashlib.sha256((p/'sv-working-after-0035.json').read_bytes()).hexdigest()}
(p/'format-audit-0035.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(json.dumps(r,ensure_ascii=False))
