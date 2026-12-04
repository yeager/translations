import re, json, html, hashlib
from pathlib import Path
import polib
root=Path(__file__).parent
orig=polib.pofile(str(root/'gnome-software-help.gnome-51.sv.original.po'))
rev=polib.pofile(str(root/'gnome-software-help.gnome-51.sv.reviewed.po'))
pot=polib.pofile(str(root/'gnome-software-help.gnome-51.latest-2026-12-04.pot'))
active=lambda p:[e for e in p if not e.obsolete and e.msgid]
o,r,s=active(orig),active(rev),active(pot)
assert len(o)==len(r)==len(s)==157
assert [(e.msgid,e.msgctxt) for e in r]==[(e.msgid,e.msgctxt) for e in s]
errors=[]
placeholder=re.compile(r"%(?:\d+\$)?[-+#0 'I]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diouxXeEfFgGaAcspn%]|\{[A-Za-z_][\w.:-]*\}|__\w+__")
tags=re.compile(r'</?(?:app|link|code|cmd|gui|em|var|_:link-[^>]+)[^>]*?>')
urls=re.compile(r'https?://[^\s<>"\']+')
for i,(a,b) in enumerate(zip(s,r),1):
 if sorted(placeholder.findall(a.msgid))!=sorted(placeholder.findall(b.msgstr)):
  errors.append((i,'placeholders',a.msgid,b.msgstr))
 if sorted(tags.findall(a.msgid))!=sorted(tags.findall(b.msgstr)):
  errors.append((i,'markup',tags.findall(a.msgid),tags.findall(b.msgstr)))
 if sorted(urls.findall(a.msgid))!=sorted(urls.findall(b.msgstr)):
  errors.append((i,'urls',urls.findall(a.msgid),urls.findall(b.msgstr)))
 if a.msgid_plural and b.msgid_plural!=a.msgid_plural: errors.append((i,'plural source mismatch'))
 if b.msgid_plural and len(b.msgstr_plural)!=len(a.msgstr_plural): errors.append((i,'plural count mismatch'))
 if a.msgid.count('&')!=b.msgstr.count('&') and '&' in a.msgid:
  errors.append((i,'accelerator-count',a.msgid.count('&'),b.msgstr.count('&')))
print('counts',len(s),'translated',sum(bool(e.msgstr) for e in r),'fuzzy',sum('fuzzy' in e.flags for e in r),'changed',sum(a.msgstr!=b.msgstr for a,b in zip(o,r)))
print('custom errors',len(errors))
for x in errors: print(x)
(root/'validation-structure-2026-12-04.json').write_text(json.dumps({'entries':len(r),'changed':sum(a.msgstr!=b.msgstr for a,b in zip(o,r)),'errors':errors},ensure_ascii=False,indent=2)+'\n')
if errors: raise SystemExit(1)
