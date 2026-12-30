from pathlib import Path
from io import BytesIO
import json
from translate.storage.jsonl10n import I18NextV4File
root=Path(__file__).resolve().parent
base=root.parent/'peach-plural-review'/'inputs'
delta=json.loads((base/'delta.json').read_text())
overlay=json.loads((root/'overlay.json').read_text())
index={(r['component'],r['key']):r for r in delta}
for r in overlay:
 target=index[(r['component'],r['key'])]
 assert target['after']==r['before'],r['key']
 target['after']=r['after']
(root/'delta-reviewed.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
pairs=json.loads((base/'pairs.json').read_text())
def setpath(obj,path,value):
 parts=path.split('.')
 for p in parts[:-1]:obj=obj.setdefault(p,{})
 assert parts[-1] not in obj,path
 obj[parts[-1]]=value
def flatten(obj,p=''):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from flatten(v,p+'.'+k if p else k)
 else:yield p,obj
out=root/'merge-only';out.mkdir(exist_ok=True)
report={}
for c in ['catalog','manage','server','dev']:
 data={}
 singles=[x for x in delta if x['component']==c]
 plurals=[x for x in pairs if x['component']==c]
 for x in singles:setpath(data,x['key'],x['after'])
 for x in plurals:
  for form in ['one','other']:setpath(data,x['key']+'_'+form,x[form]['swedish'])
 raw=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
 target=I18NextV4File(BytesIO(raw))
 source=I18NextV4File(BytesIO((base/f'source/{c}.json').read_bytes()))
 src={u.getid():u for u in source.units}
 tgt={u.getid():u for u in target.units}
 expected={'.'+x['key'] for x in singles+plurals}
 assert set(tgt)==expected,(c,'target grouping',list(set(tgt)^expected)[:5])
 assert expected<=src.keys(),(c,'missing source',list(expected-src.keys())[:5])
 for key in expected:src[key].target=tgt[key].target
 buf=BytesIO();source.serialize(buf)
 rebuilt=I18NextV4File(BytesIO(buf.getvalue()))
 units={u.getid():u for u in rebuilt.units}
 for key in expected:assert units[key].target==tgt[key].target,(c,key)
 before=dict(flatten(json.loads((base/f'source/{c}.json').read_text())))
 after=dict(flatten(json.loads(buf.getvalue())))
 allowed={x['key'] for x in singles+plurals}|{x['key']+suffix for x in plurals for suffix in ['_one','_other']}
 unexpected=[k for k in before.keys()|after.keys() if before.get(k)!=after.get(k) and k not in allowed]
 assert not unexpected,(c,unexpected[:5])
 (out/(c+'.json')).write_bytes(raw)
 report[c]={'single':len(singles),'plural':len(plurals),'verified_units':len(expected)}
(root/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
