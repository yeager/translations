import json,polib,collections
p=polib.pofile('omniget-live-en.po')
def flat(j,k=''):
 if isinstance(j,dict):
  for a,b in j.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(j,str):yield k,j
sv=dict(flat(json.load(open('omniget-live-sv.json'))))
d=dict(s.split('|',1) for s in open('omniget-common2.tsv').read().splitlines())
for k in ['Play','Top','Live','Light','Best','Period','End','Run','Queue','Link','Filter','Command','Preview','Connected','Saved','Cancelled','Finished','Resume','Update','Mute','Speed','Audio','Text','System','Media','Like','Color','Format','Stop','Done','Failed','Off','On','Best quality']:
 d.pop(k,None)
out={};qa=polib.POFile();qa.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in p:
 if sv.get(e.msgctxt) or e.msgid not in d:continue
 assert not e.msgid_plural
 x=out
 for k in e.msgctxt.split('.')[:-1]:x=x.setdefault(k,{})
 x[e.msgctxt.split('.')[-1]]=d[e.msgid]
 qa.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d[e.msgid]))
json.dump(out,open('omniget-common2.json','w'),ensure_ascii=False,indent=2)
qa.save('omniget-common2-qa.po')
print(len(qa))
