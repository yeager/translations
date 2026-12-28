import json,polib,re,collections
a=json.load(open('abstract-play-gameslib-remaining.json'))
idx=json.load(open('gameslib-variant-description-index.json'))
m={}
for tag in 'abcd':
 for l in open('gameslib-vdesc-'+tag+'.tsv'):
  i,t=l.rstrip('\n').split('|',1);assert int(i) not in m;m[int(i)]=t
assert set(m)==set(range(len(idx)))
lookup={s:m[i] for i,s in enumerate(idx)}
p=polib.POFile();p.metadata=polib.pofile('gameslib-structured.po').metadata
for x in a:
 c=x['context'];s=x['source'][0]
 if c.startswith('variants.') and c.endswith('.description'):
  t=lookup[s]
  assert re.findall(r'https?://[^ >]+',s)==re.findall(r'https?://[^ >]+',t),c
  p.append(polib.POEntry(msgctxt=c,msgid=s,msgstr=t))
p.save('gameslib-vdesc.po');print('entries',len(p))
