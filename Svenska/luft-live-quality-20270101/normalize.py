import polib,re
p=polib.pofile('catalog.po')
for e in p:
 e.msgid=re.sub(r'\s+',' ',e.msgid).strip()
 e.msgstr=re.sub(r'\s+',' ',e.msgstr).strip()
p.save('catalog-normalized.po')
