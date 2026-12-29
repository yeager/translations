import pathlib,json
b=pathlib.Path(__file__).parent;o=b/'glaze-523';rows=[];seen={}
def walk(x,path=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from walk(v,path+(k,))
 elif isinstance(x,str):yield path,x
 else:raise ValueError((path,x))
for comp in ['app','fields']:
 for path,s in walk(json.loads((o/'source'/(comp+'-en.json')).read_text())):
  if s not in seen:seen[s]=len(rows);rows.append({'id':len(rows),'source':s,'contexts':[]})
  rows[seen[s]]['contexts'].append(comp+'.'+'.'.join(path))
(o/'index.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(len(rows))
