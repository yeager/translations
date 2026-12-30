from pathlib import Path
import json,re,collections,subprocess,hashlib,polib
d=Path(__file__).resolve().parent
base=d.parent/'peach-sv-review'
repo=Path('/tmp/peach-source-review-20261230')
overrides=json.loads((d/'overrides.json').read_text())
flags=re.compile(r'(?<![\w-])--[a-z][a-z0-9-]*\b')
vars=re.compile(r'\{\{[^{}]+\}\}|%\{[^{}]+\}|\{[a-zA-Z_][\w.]*\}|%(?:\d+\$)?[sdif]')
def flat(x,p=''):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+'.'+k)
 elif isinstance(x,str):yield p,x
def update(x,p,changes):
 if isinstance(x,dict):return {k:update(v,p+'.'+k,changes) for k,v in x.items()}
 return changes.get(p,x) if isinstance(x,str) else x
delta=[];unresolved=[];summary={}
po=polib.POFile();po.metadata=polib.pofile(str(d.parent/'cacti-weathermap-history/review.po')).metadata
for comp in ['catalog','manage','server','dev']:
 source=json.loads((base/'original'/comp/'en.json').read_text())
 current=repo/('scripts/locales/en/dev.json' if comp=='dev' else f'resources/locales/en/{comp}.json')
 assert source==json.loads(current.read_text()),comp
 draft=json.loads((base/'drafts'/f'{comp}.sv.draft.json').read_text())
 en=dict(flat(source));sv=dict(flat(draft));fix=overrides.get(comp,{})
 assert set(fix)<=en.keys()
 for key,new in fix.items():
  s=en[key];old=sv[key]
  assert collections.Counter(vars.findall(s))==collections.Counter(vars.findall(new)),(comp,key,'variables')
  assert all(f in new for f in flags.findall(s)),(comp,key,'flags')
  assert s.startswith(' ')==new.startswith(' ') and s.endswith(' ')==new.endswith(' '),(comp,key,'space')
  delta.append(dict(component=comp,key=key,source=s,before=old,after=new))
  po.append(polib.POEntry(msgctxt=comp+key,msgid=s,msgstr=new))
 after=update(draft,'',fix)
 (d/'candidates').mkdir(exist_ok=True)
 (d/'candidates'/f'{comp}.sv.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
 # Build the index once, including unaffected draft strings.
 new_index=dict(flat(after))
 for k,s in en.items():
  missing=[f for f in flags.findall(s) if f not in new_index[k]]
  if missing:unresolved.append(dict(component=comp,key=k,missing=missing))
 summary[comp]={'source_strings':len(en),'reviewed_changes':len(fix),'remaining_flag_mismatches':sum(x['component']==comp for x in unresolved)}
(d/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(d/'flag-mismatches.json').write_text(json.dumps(unresolved,ensure_ascii=False,indent=2)+'\n')
(d/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
po.save(str(d/'review.po'));(d/'text.txt').write_text('\n'.join(r['after'] for r in delta)+'\n')
print('Reviewed changes',len(delta),'remaining flag mismatches',len(unresolved))
