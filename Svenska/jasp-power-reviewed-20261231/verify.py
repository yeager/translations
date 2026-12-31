import re,polib,collections
pat=re.compile(r'%%|%\d+\$[-+0-9.]*[a-zA-Z]|%[-+0-9.]*[a-zA-Z]|%\d+|%n')
errors=[]
for file in ['R-sv.po','QML-sv.po']:
 for e in polib.pofile(file):
  pairs=[(e.msgid,e.msgstr)] if not e.msgid_plural else [(e.msgid,e.msgstr_plural.get(0,'')),(e.msgid_plural,e.msgstr_plural.get(1,''))]
  for source,target in pairs:
   if not target:errors.append((file,'missing',source[:80]));continue
   a=collections.Counter(pat.findall(source));b=collections.Counter(pat.findall(target))
   if a!=b:errors.append((file,source[:80],a,b))
   if source.count('$')!=target.count('$') and '$' in source:errors.append((file,'dollar delimiters',source[:80]))
print('Format differences',len(errors))
for e in errors[:20]:print(e)
assert not errors
