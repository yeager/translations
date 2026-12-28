import json,re,polib
a=json.load(open('abstract-play-gameslib-remaining.json'))
idx=json.load(open('gameslib-variant-name-index.json'))
m={int(i):s for i,s in (l.rstrip('\n').split('|',1) for l in open('gameslib-variant-names-map.tsv'))}
keep={2,3,23,52,56,60,90,92,93,94,95,96,97,162,163,164,170,196,197,203,270,271,291,292,293,297,301,304,305,347,366,413,444,445,446,447,448,449,450,451,452,453,454,474,483,485,516,517,544}
assert set(m)|keep==set(range(len(idx))),set(range(len(idx)))-set(m)-keep
norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
lookup={s:m.get(i,s) for i,s in enumerate(idx)}
p=polib.POFile();p.metadata=polib.pofile('gameslib-structured.po').metadata
for x in a:
 c=x['context'];s=x['source'][0]
 if not (c.startswith('variants.') and c.endswith('.name')):continue
 if s in lookup:t=lookup[s]
 else:
  assert norm(s)==norm(c.split('.')[1]),(c,s)
  t=s
 p.append(polib.POEntry(msgctxt=c,msgid=s,msgstr=t))
p.save('gameslib-variant-names.po');print(len(p))
