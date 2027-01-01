from pathlib import Path
import json,re,collections,polib
p=Path(__file__).parent
root=p.parent/'peach-warning-fidelity-20270102'
src=Path.home()/'.cache/peach-source-l10n'
def flat(x,k=''):
 if isinstance(x,dict):
  for a,b in x.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(x,str):yield k,x
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
updates={}
for d in ['peach-warning-fidelity-20270102','peach-alias-context-review-20270102','peach-recovery-check-wording-20270102','peach-count-neutral-review-20270102','peach-manage-count-review-20270102','peach-not-junk-wording-20270102']:
 f=p.parent/d/'changes.json'
 if f.exists():
  for r in json.loads(f.read_text()):updates[r['component'],r['key']]=r['after']
pat=r'\{\{\s*[^{}]+?\s*\}\}'
flags=r'(?<![\w-])--[a-z][a-z0-9-]+'
report={'entries':0,'plural_base_keys':0,'empty_source':[],'missing_source':[],'interpolation_differences':[],'flag_differences':[]}
po=polib.POFile();enpo=polib.POFile()
for catalog in (po,enpo):catalog.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for f in sorted(root.glob('*.sv.json')):
 c=f.name.removesuffix('.sv.json')
 path=src/('scripts' if c=='dev' else 'resources')/'locales/zh-CN'/f'{c}.json'
 zh=dict(flat(json.loads(path.read_text())))
 en=dict(flat(json.loads((root/(c+'.en.json')).read_text())))
 for k,v in flat(json.loads(f.read_text())):
  v=updates.get((c,k),v);report['entries']+=1
  if k in zh: forms=[zh[k]]
  elif k+'_one' in zh and k+'_other' in zh:
   forms=[zh[k+'_one'],zh[k+'_other']];report['plural_base_keys']+=1
  else:
   report['missing_source'].append(c+'.'+k);continue
  if not any(forms):report['empty_source'].append(c+'.'+k);continue
  po.append(polib.POEntry(msgctxt=c+'.'+k,msgid=forms[0],msgstr=v))
  english=en.get(k,en.get(k+'_other',forms[0]))
  enpo.append(polib.POEntry(msgctxt=c+'.'+k,msgid=english or forms[0],msgstr=v))
  for label,regex in [('interpolation_differences',pat),('flag_differences',flags)]:
   source=set(t for s in forms for t in re.findall(regex,s))
   target=set(re.findall(regex,v))
   if source!=target:report[label].append(dict(key=c+'.'+k,missing=sorted(source-target),extra=sorted(target-source)))
po.save(str(p/'canonical.po'));enpo.save(str(p/'reference.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:len(v) if isinstance(v,list) else v for k,v in report.items()})
