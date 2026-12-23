import json,re
from pathlib import Path
from fluent.syntax import FluentParser
b=Path(__file__).parent
p=FluentParser()
source=p.parse((b/'en-full.ftl').read_text(encoding='utf-8'))
target=p.parse((b/'sv-reviewed.ftl').read_text(encoding='utf-8'))
errors=[]
for label,ast in [('source',source),('target',target)]:
 if any(type(x).__name__=='Junk' for x in ast.body): errors.append(f'{label}: Fluent syntax Junk node')
def messages(ast): return {x.id.name:x for x in ast.body if type(x).__name__=='Message'}
s,t=messages(source),messages(target)
if set(s)!=set(t): errors.append(f'key mismatch: {len(set(s)^set(t))}')
def pattern_text(pat):
 return ''.join(x.value if type(x).__name__=='TextElement' else '{'+type(x).__name__+'}' for x in pat.elements)
def get_all(m):
 out=[]
 if m.value: out.append(('value',pattern_text(m.value)))
 for a in m.attributes: out.append((a.id.name,pattern_text(a.value)))
 return out
checks=[]
for k in sorted(set(s)&set(t)):
 sm,tm=s[k],t[k]
 sa={a.id.name for a in sm.attributes}; ta={a.id.name for a in tm.attributes}
 if sa!=ta: errors.append(f'{k}: attributes differ {sa} {ta}')
 sp,tp=get_all(sm),get_all(tm)
 if len(sp)!=len(tp): errors.append(f'{k}: pattern count differs {len(sp)} {len(tp)}')
 for (skey,sv),(tkey,tv) in zip(sp,tp):
  # Placeholder variables and Fluent external message/function refs must remain exact.
  vars_s=sorted(re.findall(r'\$[\w-]+',sv)); vars_t=sorted(re.findall(r'\$[\w-]+',tv))
  refs_s=sorted(re.findall(r'\{\s*(-[\w-]+|[A-Za-z][\w-]*)',sv)); refs_t=sorted(re.findall(r'\{\s*(-[\w-]+|[A-Za-z][\w-]*)',tv))
  if vars_s!=vars_t: errors.append(f'{k}.{skey}: variables differ {vars_s} {vars_t}')
  if refs_s!=refs_t: errors.append(f'{k}.{skey}: Fluent references differ {refs_s} {refs_t}')
  tags_s=re.findall(r'<[^>]+>',sv); tags_t=re.findall(r'<[^>]+>',tv)
  if tags_s!=tags_t: errors.append(f'{k}.{skey}: markup differs {tags_s} {tags_t}')
  if sv.count('\n')!=tv.count('\n'): errors.append(f'{k}.{skey}: newline count differs')
 checks.append({'key':k,'attributes':sorted(sa),'patterns':len(sp)})
# Access keys must remain a one-character visible mnemonic and correspond to the translated label.
acc=t['ceno-preferences-doh-setting-enabled'].attributes
access=next(pattern_text(a.value) for a in acc if a.id.name=='accesskey')
label=next(pattern_text(a.value) for a in acc if a.id.name=='label')
if len(access)!=1 or access.casefold() not in label.casefold(): errors.append('DoH access key mismatch')
# Output natural language only (identifiers and FTL syntax omitted).
texts=[]
for m in target.body:
 if type(m).__name__!='Message': continue
 for _,v in get_all(m):
  v=re.sub(r'<[^>]*>','',v); v=re.sub(r'\{[^}]*\}','X',v); texts.append(v)
(b/'sv-reviewed-text.txt').write_text('\n'.join(texts)+'\n',encoding='utf-8')
report={'source_messages':len(s),'target_messages':len(t),'plural_selects_checked':0,'attributes_checked':sum(len(x['attributes']) for x in checks),'patterns_checked':sum(x['patterns'] for x in checks),'variables_markup_newlines_checked':sum(x['patterns'] for x in checks),'accelerator':{'value':access,'label':label},'errors':errors}
(b/'structural-qa.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
if errors: raise SystemExit(1)
