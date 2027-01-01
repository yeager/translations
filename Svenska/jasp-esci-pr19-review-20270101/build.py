from pathlib import Path
import polib
p=polib.POFile()
p.metadata={'Project-Id-Version':'jaspEsci PR 19','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.append(polib.POEntry(msgid='Cases with the outcome',msgstr='Antal fall med utfallet'))
p.save('R-sv.po');p.save('catalog.po')
Path('text.txt').write_text('Antal fall med utfallet\n')
