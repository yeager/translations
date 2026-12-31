from pathlib import Path
import json,re,collections
r=Path(__file__).resolve().parent
load=lambda p:json.loads(p.read_text())
save=lambda p,v:p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
sources={f:load(r/(f+'-en.json')) for f in ('gtui','gui','live')}
out={f:load(r/(f+'-base.json')) if f!='live' else {} for f in sources}
batches=[
 ('strata-gtui-sv-review-20261231','gtui-reviewed.json','gtui'),
 ('strata-live-sv-review-20261231','live-reviewed.json','live'),
 ('strata-monitor-sv-review-20261231','reviewed.json',None)]
seen=set()
for folder,file,family in batches:
 for key,sv in load(r.parent/folder/file).items():
  f,k=(family,key) if family else key.split(':',1)
  assert (f,k) not in seen and k not in out[f],(f,k)
  assert sorted(re.findall(r'\{\d+\}',sources[f][k]))==sorted(re.findall(r'\{\d+\}',sv)),(f,k)
  seen.add((f,k));out[f][k]=sv
# Additional exact-source matches, checked in the model-performance context.
extra={'apprev802':'Dela till X','apprev803':'Dela till Reddit',
       'apprev820':'Visa senaste resultatet','apprev842':'Förinläsning',
       'apprev902':'Avkoda','apprev909':'Läs in modellen'}
for k,sv in extra.items():
 assert k in sources['live'] and k not in out['live']
 out['live'][k]=sv
report={}
for f in sources:
 assert not out[f].keys()-sources[f].keys(),f
 save(r/(f+'-sv.partial.json'),out[f])
 report[f]={'source':len(sources[f]),'translated':len(out[f]),'missing':len(sources[f].keys()-out[f].keys())}
 save(r/(f+'-missing.json'),{k:sources[f][k] for k in sorted(sources[f].keys()-out[f].keys())})
save(r/'coverage.json',report)
print(json.dumps(report,indent=2))
