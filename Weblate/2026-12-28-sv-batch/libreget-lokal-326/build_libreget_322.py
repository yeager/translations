import json,re,polib
pairs=dict(l.rstrip('\n').split('|',1) for l in open('libreget-review-322.tsv'))
a=json.load(open('libreget-shared-more-pending.json'));done=[];pending=[]
for x in a:
 if x['key'] in pairs:
  t=pairs[x['key']]
  assert sorted(re.findall(r'\{\{[^{}]+\}\}',x['source']))==sorted(re.findall(r'\{\{[^{}]+\}\}',t))
  done.append(dict(x,translation=t,review='context-reviewed-local'))
 else:pending.append(x)
assert len(done)==len(pairs)
for name,data in [('reviewed',done),('pending',pending)]:
 json.dump(data,open('libreget-322-'+name+'.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in done:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['translation']))
p.save('libreget-322-reviewed.po');print(len(done),len(pending))
