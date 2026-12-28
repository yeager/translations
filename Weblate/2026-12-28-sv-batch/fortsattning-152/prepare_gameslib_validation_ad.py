import polib,json,collections,re
p=polib.pofile('live-sources/abstract-play/gameslib/source.po')
idx=json.load(open('gameslib-validation-index.json'))
d={idx[int(i)]:t for i,t in (s.split('|',1) for s in open('gameslib-validation-ad.tsv').read().splitlines())}
out=polib.POFile();out.metadata=polib.pofile('gameslib-structured.po').metadata
for e in p:
 if not e.msgctxt.startswith('validation.') or e.msgid not in d:continue
 t=d[e.msgid].replace(chr(92)+'n','\n')
 assert collections.Counter(re.findall(r'{{[^{}]+}}',e.msgid))==collections.Counter(re.findall(r'{{[^{}]+}}',t)),e.msgctxt
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('gameslib-validation-ad.po');print(len(out))
