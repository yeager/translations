from pathlib import Path
import polib,re,collections,json
r=Path(__file__).resolve().parent
source=polib.pofile(str(r/'R-jaspRegression.pot'))
old=polib.pofile(str(r/'R-sv.po'))
assert [e.msgid for e in source]==[e.msgid for e in old]
rows={}
for line in (r/'translations.tsv').read_text().splitlines():
 i,t=line.split('\t',1);i=int(i);assert i not in rows;rows[i]=t.replace('\\n','\n')
new=json.loads((r/'new-keys.json').read_text());nr={}
for line in (r/'new-translations.tsv').read_text().splitlines():
 i,t=line.split('\t',1);nr[int(i)]=t
assert set(rows)==set(range(len(source))) and set(nr)==set(range(len(new)))
plural={405:'använder raderna %1$d/%2$d från en kombinerad anpassning',406:'Följande prediktorer övervägdes men togs inte med: %s.',407:'Partiellt regressionsdiagram'}
out=polib.POFile();out.metadata=old.metadata.copy()
out.metadata.update({'Language':'sv','Plural-Forms':'nplurals=2; plural=n != 1;','Last-Translator':'Swedish review draft','PO-Revision-Date':'2026-12-31 00:00+0000'})
fmt=lambda s:collections.Counter(re.findall(r'%(?:\d+\$)?(?:\.\d+)?[sdif]|%%',s))
for i,e in enumerate(source):
 t=rows[i];assert fmt(e.msgid)==fmt(t),(i,e.msgid,t)
 entry=polib.POEntry(msgid=e.msgid,msgstr=t,comment=e.comment,occurrences=e.occurrences,flags=e.flags[:])
 if e.msgid_plural:
  assert i in plural and fmt(e.msgid_plural)==fmt(plural[i])
  entry.msgid_plural=e.msgid_plural;entry.msgstr='';entry.msgstr_plural={0:t,1:plural[i]}
 out.append(entry)
for i,s in enumerate(new):
 t=nr[i];assert fmt(s)==fmt(t),(s,t)
 out.append(polib.POEntry(msgid=s,msgstr=t))
out.save(str(r/'sv-candidate.po'))
live=polib.POFile();live.metadata=out.metadata.copy()
for e in out[:len(source)]:live.append(e)
live.save(str(r/'sv-live-candidate.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr or ' '.join(e.msgstr_plural.values()) for e in out)+'\n')
print('Baskatalog',len(source),'nya källkodstexter',len(new),'kandidater',len(out))
