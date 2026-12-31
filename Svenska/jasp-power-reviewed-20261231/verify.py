import re,polib,collections
pat=re.compile(r'%%|%\d+\$[-+0-9.]*[a-zA-Z]|%[-+0-9.]*[a-zA-Z]|%\d+|%n')
errors=[]
for file in ['R-sv-partial.po','QML-sv-partial.po']:
 for e in polib.pofile(file):
  if not e.msgstr:continue
  a=collections.Counter(pat.findall(e.msgid));b=collections.Counter(pat.findall(e.msgstr))
  if a!=b:errors.append((file,e.msgid[:80],a,b))
  if e.msgid.count('$')!=e.msgstr.count('$') and '$' in e.msgid:
   errors.append((file,'dollar delimiters',e.msgid[:80]))
print('Format differences',len(errors))
for e in errors[:20]:print(e)
assert not errors
