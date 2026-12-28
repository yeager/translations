import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/openexpress/openexpress/source.po'))
out=polib.POFile()
out.metadata={'Project-Id-Version':'openExpress','Language':'sv','Language-Team':'Swedish','PO-Revision-Date':'2026-12-28 00:00+0000','Last-Translator':'Swedish localization','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for line in (D/'openexpress-manual.tsv').read_text().splitlines():
 i,t=line.split('|',1);e=src[int(i)];t=t.replace(chr(92)+'n','\n')
 pat=r'\{[^{}]+\}|%(?:\([^)]+\))?[sdif]'
 assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),(i,e.msgid,t)
 out.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=t,flags=[f for f in e.flags if f!='fuzzy']))
out.save(str(D/'openexpress-manual.po'))
print(len(out))
