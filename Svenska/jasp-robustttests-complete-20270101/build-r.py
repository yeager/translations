from pathlib import Path
import polib
p=polib.pofile('pr-extract/R-source.pot')
d={int(k):v for k,v in (l.split('|',1) for l in Path('reviewed-r.tsv').read_text().splitlines())}
assert set(d)==set(range(len(p)))
for i,e in enumerate(p):e.msgstr=d[i];e.flags=[]
p.metadata={'Project-Id-Version':'jaspRobustTTests PR 255','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.save('R-sv.po')
