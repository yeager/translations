from pathlib import Path
import json,collections,polib,re
w=Path(__file__).resolve().parent
load=lambda p:json.loads(p.read_text())
r=load(w/'refs.json');paths=r['paths']
def family(n):return 'base' if n=='en.json' else n.removesuffix('-en.json')
en={family(p.name):load(p) for p in (w/'catalogs').glob('*.json')}
old={family(p.name):load(p) for p in (w/'ancestor-catalogs').glob('*.json')}
sv={}
for i,p in enumerate(paths):
 if p.startswith('app/host/src/locales/'):
  n=p.split('/')[-1];f='base' if n=='sv.json' else n.removesuffix('-sv.json');sv[f]=load(w/str(i)/'merged')
missing=[];changed=[];obsolete=[];p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for f,items in en.items():
 for k,e in items.items():
  s=sv.get(f,{}).get(k)
  if s is None:missing.append({'family':f,'key':k,'english':e});continue
  if k in old.get(f,{}) and old[f][k]!=e:
   changed.append({'family':f,'key':k,'previous_english':old[f][k],'english':e,'swedish':s})
  p.append(polib.POEntry(msgctxt=f+':'+k,msgid=e,msgstr=s))
 for k in sv.get(f,{}).keys()-items.keys():obsolete.append({'family':f,'key':k,'swedish':sv[f][k]})
out=w.parent/'strata-merge-audit-20261231';out.mkdir(exist_ok=True)
for name,data in [('missing',missing),('changed-source',changed),('obsolete',obsolete)]:
 (out/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
p.save(str(out/'catalog.po'));(out/'text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
print('missing',len(missing),'changed',len(changed),'obsolete',len(obsolete),'existing',len(p))
