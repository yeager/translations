import polib
p=polib.POFile()
p.metadata={'Project-Id-Version':'Pressbooks PR 4646 Swedish additions','Language':'sv_SE','Content-Type':'text/plain; charset=UTF-8','MIME-Version':'1.0','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.append(polib.POEntry(msgid='UPPERCASE',msgstr='VERSALER'))
p.append(polib.POEntry(msgid='unlock your theme',msgstr='lås upp ditt tema'))
p.append(polib.POEntry(msgid='%d export job queued.',msgid_plural='%d export jobs queued.',msgstr_plural={0:'%d exportjobb har lagts i kön.',1:'%d exportjobb har lagts i kön.'},flags=['php-format']))
p.save('pr4646-additions.po')
