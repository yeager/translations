import os,subprocess,tempfile,pathlib,yaml,json
repo='/tmp/dawarich-current.LIb6Rc';base='6473705a4a38d82a216b20874826ab489aa78990'
with tempfile.TemporaryDirectory() as t:
 env=os.environ|{'GIT_INDEX_FILE':t+'/index'}
 def git(*args):return subprocess.check_output(['git','-C',repo,*args],env=env)
 git('read-tree',base);git('apply','--cached',str(pathlib.Path('dawarich-privacy-review-20261231/swedish-localization.patch').resolve()))
 def flat(d,p=''):
  if isinstance(d,dict):
   for k,v in d.items():yield from flat(v,p+'.'+str(k) if p else str(k))
  elif isinstance(d,list):
   for i,v in enumerate(d):yield from flat(v,p+'.'+str(i))
  elif isinstance(d,str):yield p,d
 rows=[]
 for f in git('diff','--cached','--name-only',base).decode().splitlines():
  if not (f.endswith('.sv.yml') or f=='config/locales/sv.yml'):continue
  ef=f.replace('.sv.','.en.') if f.endswith('.sv.yml') else 'config/locales/en.yml'
  a=dict(flat(yaml.safe_load(git('show',base+':'+ef))['en']))
  b=dict(flat(yaml.safe_load(git('show',':'+f))['sv']))
  for k,s in sorted(a.items()):rows.append(dict(file=f,key=k,en=s,sv=b[k]))
 pathlib.Path('/tmp/dawarich-ledger.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 print('Ledger entries',len(rows))
