import re,json,collections
from pathlib import Path
import polib
root=Path(__file__).resolve().parent
catalogs=root.parent/'fdroid-weblate-po-upload-20270101'
baseline=root.parent/'fdroid-editorial-followup-20270101'
report={}
for slug in ('website-docs','website-pages','website-posts'):
 a=polib.pofile(str(baseline/(slug+'.sv.po'))); b=polib.pofile(str(catalogs/(slug+'.sv.po')))
 key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
 assert [key(e) for e in a]==[key(e) for e in b]
 changed=[e for e,f in zip(b,a) if e.msgstr!=f.msgstr]
 for e in changed:
  for pattern in (r'{[%{].*?[%}]}',r'%(?:\d+\$)?[sdif]',r'https?://[^\s<>"\]\)]+'):
   assert collections.Counter(re.findall(pattern,e.msgid))==collections.Counter(re.findall(pattern,e.msgstr)),e.msgid[:80]
 report[slug]={'entries':len(b),'changed':len(changed)}
(root/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
