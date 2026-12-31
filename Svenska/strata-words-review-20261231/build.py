from pathlib import Path
import json,re,polib,collections
r=Path(__file__).resolve().parent
en=json.loads((r/'source-en.json').read_text());sv={}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
marks=lambda s:collections.Counter(re.findall(r'\{\d+\}',s))
for line in (r/'diagnostics.tsv').read_text().splitlines()+(r/'goals.tsv').read_text().splitlines()+(r/'goals-followup.tsv').read_text().splitlines()+(r/'agent-followup.tsv').read_text().splitlines()+(r/'runtime-followup.tsv').read_text().splitlines()+(r/'storage-followup.tsv').read_text().splitlines()+(r/'trials-followup.tsv').read_text().splitlines()+(r/'model-followup.tsv').read_text().splitlines()+(r/'native-followup.tsv').read_text().splitlines()+(r/'controls-followup.tsv').read_text().splitlines():
 k,v=line.split('\t',1)
 assert k in en and k not in sv
 assert marks(en[k])==marks(v),(k,en[k],v)
 sv[k]=v;po.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=v))
(r/'words-sv.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
assert sv.keys()==en.keys()
(r/'remaining.json').write_text(json.dumps({k:v for k,v in en.items() if k not in sv},ensure_ascii=False,indent=2)+'\n')
po.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(sv.values())+'\n')
print('Granskade',len(sv),'av',len(en))
