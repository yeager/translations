import json,polib,collections,ast,re
tree=ast.parse(open('translate.py').read())
node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='protected' for t in n.targets))
protected=re.compile(ast.literal_eval(node.value.args[0]))
a=json.load(open('ledger.json'));p=polib.POFile()
p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for x in a:
 if x['source']:p.append(polib.POEntry(msgid=x['source'],msgstr=x['target']))
p.save('catalog.po')
open('text.txt','w').write('\n'.join(x['target'] for x in a)+'\n')
def tokens(s):
 return collections.Counter(m.group() for m in protected.finditer(s) if not (m.group().startswith('% ') and m.start()>0 and s[m.start()-1].isdigit()))
bad=[x['source'] for x in a if tokens(x['source'])!=tokens(x['target'])]
print('Formatavvikelser',len(bad));print(bad[:5])
if bad:raise SystemExit(1)
