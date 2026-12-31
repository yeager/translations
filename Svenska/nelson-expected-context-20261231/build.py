from pathlib import Path
import json,collections,ast,re,polib
r=Path(__file__).resolve().parent
src=r.parent/'nelson-sv-web-20261231'
rows=json.loads((src/'ledger.json').read_text())
changes={x['source']:x for x in json.loads((r/'changes.json').read_text())}
out={}
for x in rows:
 s=x['source'];v=x['target']
 if s in changes:
  assert changes[s]['before']==v
  v=changes[s]['after']
 out[s]=v
tree=ast.parse((src/'translate.py').read_text())
node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='protected' for t in n.targets))
protected=re.compile(ast.literal_eval(node.value.args[0]))
def tokens(s):
 return collections.Counter(m.group() for m in protected.finditer(s) if not (m.group().startswith('% ') and m.start()>0 and s[m.start()-1].isdigit()))
for s,t in out.items():
 assert tokens(s)==tokens(t),(s,t)
 assert s.count('\n')==t.count('\n'),s
(r/'sv-refined.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for s,t in out.items():p.append(polib.POEntry(msgid=s,msgstr=t))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(x['after'] for x in changes.values())+'\n')
print('Poster',len(out),'ändrade',len(changes))
