import polib,re,json
from collections import Counter
from pathlib import Path
p=polib.pofile('pressbooks-sv_SE.po')
patterns={'tokens':r'%(?:\d+\$)?[sdif]|%%|\$\d+|\$\{[^}]+\}|\{[a-z]\}|###[A-Z_]+###',
          'html':r'</?[a-zA-Z][^>]*>', 'urls':r'https?://[^\s"<>]+'}
issues=[]
for e in p:
 if not e.msgstr and not e.msgid_plural:issues.append({'source':e.msgid,'issue':'untranslated'})
 forms=list(e.msgstr_plural.items()) if e.msgid_plural else [(0,e.msgstr)]
 for n,target in forms:
  source=e.msgid if n==0 else e.msgid_plural
  for kind,pattern in patterns.items():
   a,b=Counter(re.findall(pattern,source)),Counter(re.findall(pattern,target))
   if a!=b:issues.append({'source':e.msgid,'form':n,'issue':kind,'missing':dict(a-b),'added':dict(b-a)})
Path('format-audit.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('Format differences:',len(issues))
