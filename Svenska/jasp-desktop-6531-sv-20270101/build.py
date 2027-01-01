import polib
from pathlib import Path
p=polib.POFile()
p.metadata={'Project-Id-Version':'JASP Desktop PR 6531','Language':'sv','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for source,target in [
 ('The extra options given to %s must be named, each name once.', 'De extra alternativen till %s måste ha namn, och varje namn får bara förekomma en gång.'),
 ('%1$s has no option %2$s. Options of an older version need the `version` they were written for.', '%1$s har inget alternativ som heter %2$s. För alternativ från en äldre version måste du ange den `version` som de skrevs för.')]:
 p.append(polib.POEntry(msgid=source,msgstr=target,flags=['c-format']))
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
