from pathlib import Path
from io import BytesIO
import json
from translate.storage.jsonl10n import I18NextV4File
from importlib.metadata import version
root=Path(__file__).resolve().parent
pairs=json.loads((root/'pairs.json').read_text())
def setpath(obj,path,value):
 parts=path.split('.')
 for p in parts[:-1]:obj=obj.setdefault(p,{})
 assert parts[-1] not in obj
 obj[parts[-1]]=value
def flatten(obj,p=''):
 if isinstance(obj,dict):
  for k,v in obj.items():yield from flatten(v,p+'.'+k if p else k)
 else:yield p,obj
report={}
for c in ['catalog','manage','server','dev']:
 selected=[x for x in pairs if x['component']==c]
 if not selected:
  report[c]=0;continue
 raw=(root/'source'/f'{c}.json').read_bytes()
 source=I18NextV4File(BytesIO(raw))
 original=json.loads(raw)
 target_json={}
 for row in selected:
  for form in ['one','other']:
   setpath(target_json,row['key']+'_'+form,row[form]['swedish'])
 target_bytes=(json.dumps(target_json,ensure_ascii=False,indent=2)+'\n').encode()
 out=root/'merge-only';out.mkdir(exist_ok=True)
 (out/(c+'.json')).write_bytes(target_bytes)
 target=I18NextV4File(BytesIO(target_bytes))
 src_units={u.getid():u for u in source.units}
 tgt_units={u.getid():u for u in target.units}
 assert len(tgt_units)==len(selected)
 expected={}
 for row in selected:
  key='.'+row['key']
  assert key in src_units and key in tgt_units,key
  forms=[row[f]['swedish'] for f in ['one','other']]
  assert tgt_units[key].target.strings==forms,(key,tgt_units[key].target)
  src_units[key].target=tgt_units[key].target
  expected[key]=forms
 buf=BytesIO();source.serialize(buf)
 rebuilt=I18NextV4File(BytesIO(buf.getvalue()))
 units={u.getid():u for u in rebuilt.units}
 for key,forms in expected.items():assert units[key].target.strings==forms,(key,units[key].target)
 before=dict(flatten(original));after=dict(flatten(json.loads(buf.getvalue())))
 allowed={row['key']+suffix for row in selected for suffix in ['', '_one','_other']}
 unexpected=[k for k in before.keys()|after.keys() if before.get(k)!=after.get(k) and k not in allowed]
 if unexpected:print(c,'unexpected',len(unexpected),unexpected[:12],file=__import__('sys').stderr)
 assert not unexpected, 'Unrelated changes'
 report[c]=len(expected)
print(json.dumps({'translate_toolkit':version('translate-toolkit'),'plural_groups':report,'total':sum(report.values()),'roundtrip':'passed'},indent=2))
