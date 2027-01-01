import json,pathlib,polib,re
p=pathlib.Path(__file__).parent
def flat(x,k=''):
 if isinstance(x,dict):
  for key,val in x.items():yield from flat(val,k+'.'+key if k else key)
 elif isinstance(x,str):yield k,x
changes=[]
po=polib.POFile()
po.metadata={'Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','Language':'sv'}
for f in sorted(p.glob('*.en.json')):
 c=f.name.split('.')[0]
 a=dict(flat(json.loads(f.read_text())))
 b=dict(flat(json.loads((p/f'{c}.sv.json').read_text())))
 for k,en in a.items():
  if k not in b or not en or not b[k]:continue
  sv=b[k]
  left=re.match(r'\s*',en).group()
  right=re.search(r'\s*$',en).group()
  if (bool(left),bool(right))==(sv[0].isspace(),sv[-1].isspace()):continue
  after=left+sv.strip()+right
  changes.append(dict(component=c,key=k,source=en,before=sv,after=after))
  po.append(polib.POEntry(msgctxt=c+':'+k,msgid=en,msgstr=after))
po.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Prepared',len(changes))
for r in changes:print(r['component'],r['key'],repr(r['before']),'=>',repr(r['after']))
