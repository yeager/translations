from pathlib import Path
import json,re,polib,collections
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
en=load('source-en.json');base=load('base-sv.json');updates={}
for line in (r/'updates.tsv').read_text().splitlines():
 k,v=line.split('\t',1);assert k not in updates and k in en
 updates[k]=v
assert not (en.keys()-base.keys())-updates.keys()
marks=lambda s:collections.Counter(re.findall(r'\{\d+\}',s))
for k,v in updates.items():
 assert marks(en[k])==marks(v),(k,en[k],v)
assert en['fl13']=='Missing' and base['fl13']=='saknas'
base['fl13']='Saknas'
sv={k:updates[k] if k in updates else base[k] for k in en}
(r/'files-sv.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(r/'obsolete.json').write_text(json.dumps(sorted(base.keys()-en.keys()),ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k in en:p.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=sv[k]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(sv.values())+'\n')
print('Uppdaterade',len(updates),'Totalt',len(sv),'Föråldrade',len(base.keys()-en.keys()))
