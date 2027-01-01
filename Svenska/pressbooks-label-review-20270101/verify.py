from pathlib import Path
import polib,json,gettext
r=Path(__file__).resolve().parent
a=polib.pofile(str(r.parent/'pressbooks-sv-complete-20270101/pressbooks-sv_SE.po'))
b=polib.pofile(str(r/'sv_SE.po'))
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
x={key(e):(e.msgstr,dict(e.msgstr_plural)) for e in a}
y={key(e):(e.msgstr,dict(e.msgstr_plural)) for e in b}
changes=json.loads((r/'changes.json').read_text())
assert x.keys()==y.keys()
assert {k[1] for k in x if x[k]!=y[k]}=={c['source'] for c in changes}
import subprocess,io
mo=subprocess.check_output(['msgfmt','--check-format','-o','-',str(r/'sv_SE.po')])
g=gettext.GNUTranslations(io.BytesIO(mo))
for c in changes: assert g.gettext(c['source'])==c['after']
print(len(x), 'keys and',len(changes),'changed lookups verified')
