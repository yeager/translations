import json,re,collections,polib,yaml,pathlib
m=json.load(open('helixscreen-425-manifest.json'))
v={int(x.split('|',1)[0]):x.split('|',1)[1] for x in open('helixscreen-425-sv.tsv').read().splitlines()}
assert set(v)==set(range(len(m)))
base=yaml.safe_load(pathlib.Path('helixscreen-sv-context-423.yml').read_text())['translations']
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'};log=[]
rx=re.compile(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])')
for i,x in enumerate(m):
 s=x['source'];t=v[i]
 assert collections.Counter(rx.findall(s))==collections.Counter(rx.findall(t)),(i,s,t)
 assert base[s]==x['target'],i
 base[s]=t;d.append(polib.POEntry(msgctxt=x['id'],msgid=s,msgstr=t))
 log.append({'source':s,'before':x['target'],'after':t})
pathlib.Path('helixscreen-sv-context-425.yml').write_text(yaml.safe_dump({'locale':'sv','translations':base},allow_unicode=True,sort_keys=False,width=1000000))
assert yaml.safe_load(pathlib.Path('helixscreen-sv-context-425.yml').read_text())['translations']==base
d.save('helixscreen-delta-425.po')
json.dump(log,open('helixscreen-425-review.json','w'),ensure_ascii=False,indent=2)
print('Rättade',len(log))
