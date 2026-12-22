import json, polib, re
from pathlib import Path
b=Path(__file__).parent
s=polib.pofile(str(b/'2026-12-22-darktable-ui-en.po'))
t=polib.pofile(str(b/'2026-12-22-darktable-sv-reviewed.po'))
old=polib.pofile(str(b/'2026-12-22-darktable-upstream-sv-5.8.0.po'))
d=polib.pofile(str(b/'2026-12-22-darktable-sv-delta.po'))
def key(e): return (e.msgctxt,e.msgid,e.msgid_plural)
sm={key(e):e for e in s if not e.obsolete}; tm={key(e):e for e in t if not e.obsolete}; om={key(e):e for e in old if not e.obsolete}
patterns={
 'printf':re.compile(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn%]'),
 'dollar_vars':re.compile(r'\$\([^)]+\)'),
 'brace_vars':re.compile(r'\{[^{}]+\}'),
 'markup':re.compile(r'</?[A-Za-z][^>]*>'),
 'urls':re.compile(r'https?://[^\s<>]+'),
}
issues=[]
for e in d:
 q=tm[key(e)]
 for name,pat in patterns.items():
  if sorted(pat.findall(e.msgid))!=sorted(pat.findall(q.msgstr)): issues.append({'msgid':e.msgid,'check':name,'source':pat.findall(e.msgid),'target':pat.findall(q.msgstr)})
 for name,fn in [('newlines',lambda x:x.count('\n')),('accelerator_underscores',lambda x:x.count('_'))]:
  if fn(e.msgid)!=fn(q.msgstr): issues.append({'msgid':e.msgid,'check':name,'source':fn(e.msgid),'target':fn(q.msgstr)})
 if e.msgid_plural: issues.append({'msgid':e.msgid,'check':'unexpected_plural'})
expected_corrections={e.msgid for e in t if e.msgid.startswith('[PATH') or e.msgid in {'working...', "can't change image in GIMP plugin mode"} or e.msgid.startswith('clipping threshold for the black point,')}
changed={e.msgid for e in t if key(e) in om and (e.msgstr!=om[key(e)].msgstr or dict(e.msgstr_plural)!=dict(om[key(e)].msgstr_plural))}
summary={'source':len(sm),'reviewed':len(tm),'delta':len(d),'fuzzy':sum('fuzzy' in e.flags for e in t),'empty':sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in t),'existing_upstream_equal':sum(1 for k,e in om.items() if k in tm and e.msgstr==tm[k].msgstr and dict(e.msgstr_plural)==dict(tm[k].msgstr_plural)),'expected_existing_corrections':len(expected_corrections),'actual_existing_corrections':len(changed),'unexpected_corrections':sorted(changed-expected_corrections),'missed_expected_corrections':sorted(expected_corrections-changed),'format_issues':issues}
json.dump(summary,open(b/'2026-12-22-darktable-custom-structure.json','w'),ensure_ascii=False,indent=2)
(b/'2026-12-22-darktable-new-text.txt').write_text('\n'.join(e.msgstr for e in d if e.msgstr)+'\n')
print(summary)
