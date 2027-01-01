import polib,json,re,subprocess,tempfile,gettext
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'pressbooks-sv-complete-20270101/pressbooks-sv_SE.po'
po=polib.pofile(str(base))
changes=[]
for e in po:
 old=e.msgstr
 if e.msgid.startswith(('Your account has been activated.','Your book at ')) and 'Ditt lösenord och inloggningsanvisningarna' in old:
  e.msgstr=old.replace('Ditt lösenord och inloggningsanvisningarna','Ditt lösenord och dina inloggningsanvisningar')
 if e.msgid.startswith('This book is private, and accessible only to registered users.') and 'din egna' in old:
  e.msgstr=old.replace('din egna','din egen')
 if old!=e.msgstr:
  assert re.findall(r'%(?:\d+\$)?[a-zA-Z]',old)==re.findall(r'%(?:\d+\$)?[a-zA-Z]',e.msgstr)
  assert re.findall(r'<[^>]+>',old)==re.findall(r'<[^>]+>',e.msgstr)
  changes.append({'source':e.msgid,'before':old,'after':e.msgstr})
assert len(changes)==3,len(changes)
po.save(str(p/'pressbooks-sv_SE.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
focused=polib.POFile();focused.metadata=po.metadata
for c in changes:focused.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
focused.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
with tempfile.TemporaryDirectory(dir=p) as d:
 mo=Path(d)/'sv.mo'
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),str(p/'pressbooks-sv_SE.po')],check=True)
 with mo.open('rb') as f:tr=gettext.GNUTranslations(f)
 for c in changes:assert tr.gettext(c['source'])==c['after']
