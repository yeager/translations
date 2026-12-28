import polib,json,pathlib
src=polib.pofile('live-sources/abstract-play/gameslib-results/source.po')
rows={}
for p in sorted(pathlib.Path('.').glob('abstract-results-reviewed-*.tsv')):
 for l in p.read_text().splitlines():
  i,t=l.split('|',1);i=int(i);assert i not in rows;rows[i]=t
assert set(rows)==set(range(len(src))),(len(rows),len(src))
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
out={}
for i,e in enumerate(src):
 t=rows[i];po.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
 x=out
 for k in e.msgctxt.split('.')[:-1]:x=x.setdefault(k,{})
 x[e.msgctxt.split('.')[-1]]=t
po.save('abstract-results-complete-local.po')
json.dump(out,open('abstract-results-complete-local.json','w'),ensure_ascii=False,indent=2)
print('complete local proposals',len(po))
