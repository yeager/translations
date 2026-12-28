import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/ferret/app/source.po'))
v={int(i):t for i,t in (s.split('|',1) for s in (D/'ferret-manual-a.tsv').read_text().splitlines())}
out=polib.POFile();out.metadata={'Project-Id-Version':'Ferret','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pat=r'\{[\w]+\}|</?\d+>|\{[A-Z_]+\}'
for i,t in v.items():
 e=src[i]
 if not e.msgid[:1].isspace():t=t.lstrip()
 if not e.msgid[-1:].isspace():t=t.rstrip()
 assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'ferret-manual-combined.po'));print('entries',len(out))
