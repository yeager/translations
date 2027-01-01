from pathlib import Path
import collections,json,re,polib
r=Path(__file__).resolve().parent
load=lambda f:json.loads((r/f).read_text())
def flat(d,k=()):
 if isinstance(d,dict):
  for a,b in d.items():yield from flat(b,k+(a,))
 else:yield '.'.join(k),d
en=dict(flat(load('source-en.json')));sv=dict(flat(load('sv-common.json')))
assert en.keys()==sv.keys()
marks=lambda s:collections.Counter(re.findall(r'{{.*?}}',s))
p=polib.POFile();p.metadata={'Project-Id-Version':'Homepage Swedish review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
for k,s in en.items():
 t=sv[k]
 assert isinstance(s,str) and isinstance(t,str) and t.strip(),k
 assert marks(s)==marks(t),(k,s,t)
 p.append(polib.POEntry(msgctxt=k,msgid=s,msgstr=t))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(sv.values())+'\n')
print('Kontrollerade',len(en),'nycklar')
