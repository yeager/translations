from pathlib import Path
import json,re,collections
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
save=lambda n,v:(r/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
report={}
for f in ('gtui','gui','live'):
 en=load(f+'-en.json');base=load(f+'-sv.partial.json');new=load(f+'-reviewed.json')
 assert not base.keys() & new.keys(),f
 base.update(new)
 assert base.keys()==en.keys(),(f,en.keys()-base.keys(),base.keys()-en.keys())
 marks=lambda s:collections.Counter(re.findall(r'\{\d+\}',s))
 mismatches=[k for k in en if marks(en[k])!=marks(base[k])]
 report[f]={'source':len(en),'translated':len(base),'placeholder_mismatches':mismatches}
 save(f+'-sv.json',{k:base[k] for k in en})
save('coverage.json',report)
print(json.dumps(report,indent=2))
