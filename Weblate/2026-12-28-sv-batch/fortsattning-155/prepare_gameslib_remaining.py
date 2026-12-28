import json,sys,polib
tag,category=sys.argv[1:3]
a=[x for x in json.load(open('abstract-play-gameslib-remaining.json')) if x['context'].startswith(category+'.')]
d={int(i):s for i,s in (line.rstrip('\n').split('|',1) for line in open('gameslib-'+tag+'.tsv'))}
p=polib.POFile();p.metadata=polib.pofile('gameslib-structured.po').metadata
for i,t in d.items():
 x=a[i];p.append(polib.POEntry(msgctxt=x['context'],msgid=x['source'][0],msgstr=t.replace(chr(92)+'n','\n')))
p.save('gameslib-'+tag+'.po');print(len(p))
