from pathlib import Path
import polib,subprocess,tempfile,gettext,json,collections
root=Path(__file__).resolve().parent
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
report={}
for domain in ('django','djangojs'):
 source=polib.pofile(str(root/(domain+'.pot')))
 target=polib.pofile(str(root/(domain+'.sv.po')))
 assert {key(e) for e in source}=={key(e) for e in target}
 assert all('fuzzy' not in e.flags and (e.msgstr or e.msgstr_plural) for e in target)
 with tempfile.TemporaryDirectory() as tmp:
  mo=Path(tmp)/'test.mo'
  subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),str(root/(domain+'.sv.po'))],check=True)
  with mo.open('rb') as f:tr=gettext.GNUTranslations(f)
  for e in target:
   if e.msgid_plural:
    for n in (1,2,0):
     expected=e.msgstr_plural[0 if n==1 else 1]
     actual=tr.npgettext(e.msgctxt,e.msgid,e.msgid_plural,n) if e.msgctxt else tr.ngettext(e.msgid,e.msgid_plural,n)
     assert actual==expected,(e.msgid,n)
   else:
    actual=tr.pgettext(e.msgctxt,e.msgid) if e.msgctxt else tr.gettext(e.msgid)
    assert actual==e.msgstr,e.msgid
 report[domain]={'entries':len(target),'plural_entries':sum(bool(e.msgid_plural) for e in target),'lookup_test':True}
(root/'verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
