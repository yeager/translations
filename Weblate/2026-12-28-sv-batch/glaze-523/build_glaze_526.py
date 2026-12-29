import pathlib,json,re,collections,polib
b=pathlib.Path(__file__).parent;o=b/'glaze-523';idx=json.loads((o/'index.json').read_text())
d={}
for l in (o/'sv.tsv').read_text().splitlines():
 i,v=l.split('|',1);i=int(i);assert i not in d;d[i]=idx[i]['source'] if v=='=' else v
assert set(d)==set(range(len(idx)))
rx=re.compile(r'\{\{[^{}]+\}\}|\{[^{}]+\}|</?[A-Za-z][^>]*>')
bad=[]
for x in idx:
 s=x['source'];t=d[x['id']]
 if collections.Counter(rx.findall(s))!=collections.Counter(rx.findall(t)):bad.append((x['id'],s,t))
assert not bad,bad
mapping={x['source']:d[x['id']] for x in idx}
def convert(x):
 if isinstance(x,dict):return {k:convert(v) for k,v in x.items()}
 return mapping[x]
def walk(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from walk(v,p+(k,))
 else:yield p,x
(o/'sv').mkdir(exist_ok=True)
po=polib.POFile();po.metadata={'Project-Id-Version':'Glaze','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for c in ['app','fields']:
 src=json.loads((o/'source'/(c+'-en.json')).read_text());sv=convert(src)
 (o/'sv'/(c+'.json')).write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
 a=dict(walk(src));t=dict(walk(sv));assert a.keys()==t.keys()
 for k,v in a.items():po.append(polib.POEntry(msgctxt=c+'.'+'.'.join(k),msgid=v,msgstr=t[k]))
po.save(str(o/'qa.po'));(o/'text.txt').write_text('\n'.join(d.values()))
print('unique',len(idx),'leaves',len(po),'tokens OK')
