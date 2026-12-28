import json,polib
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
sv=dict(flat(json.load(open('omniget-live-sv.json'))))
d=dict(s.split('|',1) for s in open('omniget-common3.tsv').read().splitlines())
p=polib.pofile('omniget-live-en.po');out={};qa=polib.POFile();qa.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in p:
 if sv.get(e.msgctxt) or e.msgid not in d or e.msgid_plural:continue
 if e.msgid=='Removed' and not e.msgctxt.startswith('league.'):continue
 if e.msgid=='Record' and not e.msgctxt.startswith('downloads.tools.live_record.'):continue
 x=out
 for k in e.msgctxt.split('.')[:-1]:x=x.setdefault(k,{})
 x[e.msgctxt.split('.')[-1]]=d[e.msgid]
 qa.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d[e.msgid]))
json.dump(out,open('omniget-common3.json','w'),ensure_ascii=False,indent=2)
qa.save('omniget-common3-qa.po');print(len(qa))
