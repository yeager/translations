import json,polib
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
live=dict(flat(json.load(open('omniget-live-sv.json'))));p=polib.pofile('omniget-live-en.po')
out={};q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
expected={}
for line in open('omni-correction.tsv').read().splitlines():
 i,t=line.split('|',1);e=p[int(i)];assert live.get(e.msgctxt) and live[e.msgctxt]!=t
 expected[e.msgctxt]=live[e.msgctxt]
 x=out
 for k in e.msgctxt.split('.')[:-1]:x=x.setdefault(k,{})
 x[e.msgctxt.split('.')[-1]]=t
 q.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
json.dump(out,open('omni-correction.json','w'),ensure_ascii=False,indent=2)
json.dump(expected,open('omni-correction-expected.json','w'),ensure_ascii=False,indent=2)
q.save('omni-correction.po')
