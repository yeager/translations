from pathlib import Path
import json,re,polib
r=Path(__file__).parent
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenClaw','Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
ledger=[]
def lines(p):return [json.loads(l) for l in p.read_text().splitlines()]
def flat(rows):return {(sid,row[1]):row[2] for row in rows[1:] for sid in [row[0],*row[4:]]}
for d in sorted(r.glob('199*')):
 if d.name.startswith('199526'):
  a,b=flat(lines(d/'new')),flat(lines(d/'candidate'))
  assert a.keys()==b.keys()
  for k in a:
   if a[k]!=b[k]:
    ledger.append(dict(file=d.name,source=k[1],before=a[k],after=b[k]))
    po.append(polib.POEntry(msgctxt=d.name+' '+k[0],msgid=k[1],msgstr=b[k]))
 else:
  a,b=[json.loads((d/f).read_text()) for f in ('new','candidate')]
  assert a['strings'].keys()==b['strings'].keys()
  for k,e in a['strings'].items():
   x=e.get('localizations',{}).get('sv');y=b['strings'][k].get('localizations',{}).get('sv')
   if x!=y:
    assert x and y
    def restore(obj):
     import copy
     z=copy.deepcopy(obj);z['strings'][k].setdefault('localizations',{})['sv']=x;return z
    # Compare all non-Swedish content after reverting Swedish entries below.
    ledger.append(dict(file=d.name,source=k,before=x,after=y))
    def texts(v):
     if isinstance(v,dict):
      if 'stringUnit' in v:return v['stringUnit']['value']
     return str(v)
    po.append(polib.POEntry(msgctxt=d.name,msgid=k,msgstr=texts(y)))
    b['strings'][k]['localizations']['sv']=x
  assert a==b,'Non-Swedish content changed'
po.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
(r/'ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print('Verified changed Swedish entries',len(ledger))
