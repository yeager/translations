import pathlib,polib,json,copy
r=pathlib.Path(__file__).resolve().parent
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
source=polib.pofile('fdroid-source-revalidation-20261231/website-docs.po')
local=polib.pofile('fdroid-docs-rendered-current-20261231/website-docs.sv.po')
old={key(e):e for e in local if not e.obsolete}
out=polib.POFile();out.metadata=local.metadata;out.header=local.header
added=[]
for e in source:
 if e.obsolete:continue
 x=copy.deepcopy(e)
 if key(e) in old:
  o=old[key(e)];x.msgstr=o.msgstr;x.msgstr_plural=o.msgstr_plural.copy()
  x.flags=o.flags[:]
 else:
  assert not e.msgid_plural
  x.msgstr=e.msgid
  x.flags=[f for f in x.flags if f!='fuzzy']
  added.append(e.msgid)
 out.append(x)
out.save(str(r/'website-docs.sv.po'))
assert not out.untranslated_entries() and not out.fuzzy_entries()
(r/'alignment.json').write_text(json.dumps({'active':len(out),'copied_source_code':added,'removed_old_keys':len(old.keys()-{key(e) for e in out})},ensure_ascii=False,indent=2))
