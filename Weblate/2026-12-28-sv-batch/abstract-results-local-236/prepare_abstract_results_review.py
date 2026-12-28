import polib,json,re,collections,pathlib
D=pathlib.Path('.')
src=polib.pofile('live-sources/abstract-play/gameslib-results/source.po')
for path in sorted(D.glob('abstract-results-reviewed-*.tsv')):
 out=polib.POFile();out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
 for line in path.read_text().splitlines():
  i,t=line.split('|',1);e=src[int(i)]
  ph=lambda s:collections.Counter(re.findall(r'\{\{[^{}]+\}\}|\{[^{}]+\}|%(?:\d+|n)',s))
  assert ph(e.msgid)==ph(t),(i,e.msgid,t)
  out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
 out.save(str(path).replace('reviewed','qa').replace('.tsv','.po'))
 print(path,len(out))
