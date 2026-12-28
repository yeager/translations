import json,polib,sys
tag=sys.argv[1]
a=json.load(open('abstract-play-gameslib-remaining.json'))
idx=json.load(open('gameslib-description-index.json'))
m={idx[int(i)]:t for i,t in (l.rstrip('\n').split('|',1) for l in open('gameslib-desc-'+tag+'.tsv'))}
p=polib.POFile();p.metadata=polib.pofile('gameslib-structured.po').metadata
for x in a:
 s=x['source'][0];c=x['context']
 if c.startswith('descriptions.') and s in m:p.append(polib.POEntry(msgctxt=c,msgid=s,msgstr=m[s]))
p.save('gameslib-desc-'+tag+'.po');print(len(p))
