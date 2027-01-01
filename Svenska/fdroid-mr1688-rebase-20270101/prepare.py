import os,subprocess,tempfile,json,yaml,difflib
from pathlib import Path
p=Path(__file__).parent.resolve(); repo=p.parent/'fdroid-website-sv'
base='d191fea4ff34483ce4526d756d414e59dca4826c'
old='2d2a97d8ff29950d48af7ed7b5b15fdd88ef55ce'
def git(*a,**kw):return subprocess.check_output(['git','-C',str(repo),*a],**kw)
def config(ref):return git('show',ref+':_config.yml').decode()
master=config(base); branch=config(old)
a=yaml.safe_load(master);b=yaml.safe_load(branch)
assert 'sv' not in a['languages'] and 'sv' in b['languages']
oldline=next(x for x in master.splitlines() if x.startswith('languages:'))
new=oldline.replace('sq, tr','sq, sv, tr')
assert new!=oldline
result=master.replace(oldline,new,1)
assert yaml.safe_load(result)=={**a,'languages':sorted(a['languages']+['sv'])}
assert [x for x in b['languages'] if x!='sv']==a['languages']
(p/'_config.yml').write_text(result)
(p/'enable-swedish.patch').write_text(''.join(difflib.unified_diff(master.splitlines(True),result.splitlines(True),fromfile='a/_config.yml',tofile='b/_config.yml')))
blob=git('hash-object','-w','--stdin',input=result.encode()).decode().strip()
entries=git('ls-tree',base).decode().splitlines()
changed=0
for i,line in enumerate(entries):
 if line.endswith('\t_config.yml'):
  entries[i]='100644 blob '+blob+'\t_config.yml';changed+=1
assert changed==1
tree=git('mktree',input=('\n'.join(entries)+'\n').encode()).decode().strip()
name,email=git('show','-s','--format=%an%n%ae',old).decode().splitlines()
env={**os.environ,'GIT_AUTHOR_NAME':name,'GIT_AUTHOR_EMAIL':email,'GIT_COMMITTER_NAME':name,'GIT_COMMITTER_EMAIL':email}
commit=git('commit-tree',tree,'-p',base,input=b'Enable Swedish website localization\n',env=env).decode().strip()
(p/'refs.json').write_text(json.dumps({'base':base,'old':old,'candidate':commit},indent=2)+'\n')
print(commit)
