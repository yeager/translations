import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/abstract-play/frontend/source.po'))
out=polib.POFile();out.metadata=polib.pofile(str(D/'openexpress-manual.po')).metadata
for line in (D/'abstract-frontend-manual.tsv').read_text().splitlines():
 i,t=line.split('|',1);e=src[int(i)]
 pat=r'\{\{[^{}]+\}\}|\{[^{}]+\}'
 assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),i
 assert not e.msgid_plural,i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=[f for f in e.flags if f!='fuzzy']))
out.save(str(D/'abstract-frontend-manual.po'));print(len(out))
