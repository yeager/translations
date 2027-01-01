import polib,subprocess,tempfile,gettext,json,re
from pathlib import Path
base=polib.pofile('current.po');p=polib.pofile('pressbooks-sv_SE.po')
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
assert [key(e) for e in base]==[key(e) for e in p]
changed=[]
for a,b in zip(base,p):
 if (a.msgstr,a.msgstr_plural)!=(b.msgstr,b.msgstr_plural):
  changed.append(b)
assert len(changed)==1395
new=sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in base)
assert new==1326
with tempfile.TemporaryDirectory() as d:
 mo=Path(d)/'pressbooks.mo'
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),'pressbooks-sv_SE.po'],check=True,capture_output=True)
 with mo.open('rb') as f:tr=gettext.GNUTranslations(f)
 n=0
 for e in changed:
  if e.msgid_plural:
   for count,index in [(1,0),(2,1),(0,1)]:
    result=tr.npgettext(e.msgctxt,e.msgid,e.msgid_plural,count) if e.msgctxt else tr.ngettext(e.msgid,e.msgid_plural,count)
    assert result==e.msgstr_plural[index],key(e);n+=1
  else:
   result=tr.pgettext(e.msgctxt,e.msgid) if e.msgctxt else tr.gettext(e.msgid)
   assert result==e.msgstr,key(e);n+=1
print(json.dumps({'entries':len(p),'translated':len(p.translated_entries()),'new':new,'revised':len(changed)-new,'gettext_lookups':n,'remaining':len(p.untranslated_entries())},indent=2))
