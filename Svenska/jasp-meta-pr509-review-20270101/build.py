import polib
from pathlib import Path
rows=[
 ('%1$s: %2$s Matrix','%1$s: %2$s-matris'),
 ('CFI','CFI'),
 ('Power function','Potensfunktion'),
 ('Number of Estimates','Antal skattningar'),
 ('Number of Observations','Antal observationer'),
 ('Correlation','Korrelation'),
 ('Covariance','Kovarians'),
 ('Half-normal','Halvnormal'),
 ('Negative exponential','Negativ exponentialfunktion'),
 ('Negative exponential power','Negativ exponentialpotens'),
 ('Step function','Trappfunktion'),
 ('Logistic','Logistisk'),
]
p=polib.POFile()
p.metadata={'Project-Id-Version':'jaspMetaAnalysis PR 509','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for source,target in rows:
 p.append(polib.POEntry(msgid=source,msgstr=target))
p.save('R-sv.po')
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
