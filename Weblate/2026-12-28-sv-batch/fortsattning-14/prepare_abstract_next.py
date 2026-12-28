import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/abstract-play/frontend/source.po'))
out=polib.POFile();out.metadata=polib.pofile(str(D/'abstract-frontend-manual.po')).metadata
pat=r'\{\{[^{}]+\}\}|\{[^{}]+\}|<[^<>]+>|%(?:\([^)]+\))?[sd]'
for line in ((D/'abstract-frontend-next.tsv').read_text()+(D/'abstract-frontend-more.tsv').read_text()+(D/'abstract-frontend-more2.tsv').read_text()+(D/'abstract-frontend-more3.tsv').read_text()+(D/'abstract-frontend-more4.tsv').read_text()+(D/'abstract-frontend-more5.tsv').read_text()+(D/'abstract-frontend-more6.tsv').read_text()+(D/'abstract-frontend-more7.tsv').read_text()+(D/'abstract-frontend-more8.tsv').read_text()+(D/'abstract-frontend-more9.tsv').read_text()+(D/'abstract-frontend-more10.tsv').read_text()+(D/'abstract-frontend-more11.tsv').read_text()+(D/'abstract-frontend-more12.tsv').read_text()+(D/'abstract-frontend-more13.tsv').read_text()+(D/'abstract-frontend-more14.tsv').read_text()).splitlines():
 i,t=line.split('|',1);t=t.replace('\\n','\n');e=src[int(i)]
 assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),(i,e.msgid,t)
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=[f for f in e.flags if f!='fuzzy']))
out.save(str(D/'abstract-frontend-next.po'));print('entries',len(out))
