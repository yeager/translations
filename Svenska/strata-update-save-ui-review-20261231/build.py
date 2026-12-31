from pathlib import Path
import json,re,polib,collections
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
save=lambda n,v:(r/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
marks=lambda s:collections.Counter(re.findall(r'\{\d+\}',s))
for f in ('upd','sav','ui'):
 en=load(f+'-en.json');base=load(f+'-base.json');updates={}
 for line in (r/(f+'.tsv')).read_text().splitlines():
  k,v=line.split('\t',1);assert k in en and k not in updates
  assert marks(en[k])==marks(v),(k,en[k],v)
  updates[k]=v
 assert not (en.keys()-base.keys())-updates.keys()
 (r/(f+'-obsolete.json')).write_text(json.dumps(sorted(base.keys()-en.keys()),ensure_ascii=False,indent=2)+'\n')
 sv={k:updates[k] if k in updates else base[k] for k in en}
 assert all(marks(en[k])==marks(sv[k]) for k in en)
 save(f+'-sv.json',sv)
 for k in en:po.append(polib.POEntry(msgctxt=f+':'+k,msgid=en[k],msgstr=sv[k]))
 print(f,'uppdaterade',len(updates),'totalt',len(sv))
po.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
