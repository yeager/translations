import polib,re,json
from collections import Counter
from pathlib import Path
out={}
for n in ['docs','pages','posts']:
 a=polib.pofile(str(Path('../fdroid-sv-aligned-20270101')/f'website-{n}.sv.po'))
 b=polib.pofile(f'website-{n}.sv.po')
 key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
 assert [key(e) for e in a]==[key(e) for e in b]
 changes=0
 for old,new in zip(a,b):
  if old.msgstr!=new.msgstr:
   changes+=1
   for pat in [r'\]\(([^)\s]+)\)',r'{{.*?}}|{%.*?%}',r'%(?:\d+\$)?[sdif]',r'`([^`\n]+)`']:
    assert Counter(re.findall(pat,old.msgstr,re.S))==Counter(re.findall(pat,new.msgstr,re.S)),(n,old.msgid[:50],pat)
 out[n]={'entries':len(b),'changed':changes}
assert sum(x['changed'] for x in out.values())==4
print(json.dumps(out,indent=2))
