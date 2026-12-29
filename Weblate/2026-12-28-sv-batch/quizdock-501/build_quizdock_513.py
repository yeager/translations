import pathlib,json,re,collections,polib
b=pathlib.Path(__file__).parent;o=b/'quizdock-501'
index=json.loads((o/'index.json').read_text())
d={}
for line in (o/'sv.tsv').read_text().splitlines():
 k,v=line.split('|',1);k=int(k);assert k not in d;d[k]=v.replace(r'\n','\n')
assert set(d)==set(range(len(index)))
d[1846]='Språk för varje quiz'
d[2082]='Varumärkesprofil'
d[2126]='Identitet och varumärkesprofil'
d[2191]='Gemenskapsbutiker'
d[1873]='Sammanlagd placering'
d[1695]='Sidan använder HTTPS. En lokal http://-adress visar en varning på telefoner. En offentlig adress med certifikat undviker det.'
rx=re.compile(r'\{\{[^{}]+\}\}|\{[^{}]+\}|<[^>]+>')
issues=[]
for x in index:
 s=x['source'];t=d[x['id']]
 if collections.Counter(rx.findall(s))!=collections.Counter(rx.findall(t)) or s.count('\n')!=t.count('\n') or s[:1].isspace()!=t[:1].isspace() or s[-1:].isspace()!=t[-1:].isspace():issues.append((x['id'],s,t))
assert not issues,issues[:20]
mapping={x['source']:d[x['id']] for x in index}
def convert(v):
 if isinstance(v,dict):return {k:convert(w) for k,w in v.items()}
 assert isinstance(v,str);return mapping[v]
def leaves(v,path=()):
 if isinstance(v,dict):
  for k,w in v.items():yield from leaves(w,path+(k,))
 else:yield path,v
(o/'sv').mkdir(exist_ok=True)
po=polib.POFile();po.metadata={'Project-Id-Version':'QuizDock','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
n=0
for f in sorted((o/'source').glob('*.json')):
 src=json.loads(f.read_text());sv=convert(src)
 (o/'sv'/f.name).write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
 ss=dict(leaves(src));tt=dict(leaves(sv));assert ss.keys()==tt.keys()
 for k,s in ss.items():
  po.append(polib.POEntry(msgctxt=f.stem+'.'+'.'.join(k),msgid=s,msgstr=tt[k]));n+=1
po.save(str(o/'qa.po'))
(o/'text.txt').write_text('\n'.join(d.values()))
(o/'structural.json').write_text(json.dumps({'unique':len(d),'leaves':n,'components':len(list((o/'sv').glob('*.json'))),'token_newline_boundary_errors':0},indent=2))
print((o/'structural.json').read_text())
