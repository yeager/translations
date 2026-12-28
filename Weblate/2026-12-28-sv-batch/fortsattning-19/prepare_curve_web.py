import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/curvemole/website/source.po'))
vals={}
for f in ['curve-web-next.tsv','curve-web-html.tsv']:
 vals.update({int(i):t for i,t in (x.split('|',1) for x in (D/f).read_text().splitlines())})
for x in (D/'curve-web-spans.tsv').read_text().splitlines():
 i,label,body=x.split('|',2);m=re.fullmatch(r'<span>.*?</span>(.*)',src[int(i)].msgid)
 assert m,i
 vals[int(i)]='<span>'+label+'</span> '+body
out=polib.POFile();out.metadata={'Project-Id-Version':'CurveMole','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pat=r'<[^<>]+>|\{[^{}]+\}|%\([^)]+\)[a-zA-Z]|%[sd]'
for i,t in sorted(vals.items()):
 e=src[i]
 assert collections.Counter(re.findall(pat,e.msgid))==collections.Counter(re.findall(pat,t)),(i,e.msgid,t)
 assert not e.msgid_plural,i
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=[f for f in e.flags if f!='fuzzy']))
out.save(str(D/'curve-web-next.po'));print('entries',len(out))
