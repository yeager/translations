import re, json, collections, sys
import polib
pat=re.compile(r'\{\{.*?\}\}|\{%.*?%\}|\$\{[^}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]',re.S)
code=re.compile(r'`([^`\n]+)`')
out={}
for f in sys.argv[1:]:
 p=polib.pofile(f)
 exceptions=[]
 for i,e in enumerate(p):
  a,b=(collections.Counter(pat.findall(s)) for s in (e.msgid,e.msgstr))
  if a-b:raise SystemExit(f'Unmatched template or placeholder at {f}:{i}')
  a,b=(collections.Counter(code.findall(s)) for s in (e.msgid,e.msgstr))
  if a-b:exceptions.append({'index':i,'source_code_spans':list((a-b).elements()),'target_code_spans':list((b-a).elements())})
 out[f]={'entries':len(p),'empty':sum(not e.msgstr for e in p),'fuzzy':sum('fuzzy' in e.flags for e in p),'code_span_candidates':exceptions}
print(json.dumps(out,ensure_ascii=False,indent=2))
