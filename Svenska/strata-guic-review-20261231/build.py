from pathlib import Path
import json,re,polib,collections
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
save=lambda n,v:(r/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
en=load('source-en.json');sv=load('base-sv.json');added={}
for line in (r/'tasks.tsv').read_text().splitlines():
 n,s=line.split('\t',1);added['tskr'+n]=s.replace('\\n','\n')
for line in (r/'plan.tsv').read_text().splitlines():
 k,s=line.split('\t',1);assert k not in added;added[k]=s
assert not sv.keys() & added.keys()
assert sv.keys() | added.keys()==en.keys(),(en.keys()-sv.keys(),(sv.keys()|added.keys())-en.keys())
marks=lambda s:collections.Counter(re.findall(r'\{\d+\}',s))
for k,v in added.items():
 assert marks(en[k])==marks(v),(k,en[k],v)
 assert en[k].count('\n')==v.count('\n'),k
assert en['guic94']=='Sections' and sv['guic94']=='sektioner'
sv['guic94']='Sektioner'
sv.update(added);save('guic-sv.json',{k:sv[k] for k in en})
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k in en:p.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=sv[k]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('Nyöversatta',len(added),'Totalt',len(sv))
