import polib,re,collections,json
from pathlib import Path
out={}
pat=re.compile(r'%(?:\d+\$[a-zA-Z]|\d+|\([^)]+\)[a-zA-Z]|[sdif])|\{[\w.]+(?:![rsa])?(?::[^{}]*)?\}')
for name in ['main','changelog']:
 a=polib.pofile(name+'.po');b=polib.pofile(name+'-candidate.po')
 key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
 assert [key(e) for e in a]==[key(e) for e in b]
 bad=[]
 for e in b:
  for t in (list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]):
   if not t:bad.append([e.msgid,'empty']);continue
   if collections.Counter(pat.findall(e.msgid))!=collections.Counter(pat.findall(t)):bad.append([e.msgid,'placeholder'])
 out[name]={'entries':len(b),'fuzzy':sum('fuzzy' in e.flags for e in b),'changed':sum((x.msgstr,x.msgstr_plural)!=(y.msgstr,y.msgstr_plural) for x,y in zip(a,b)),'issues':bad}
Path('verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False))
