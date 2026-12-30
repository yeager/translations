import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/lobehub';branch='feat/swedish-locale'
expected='c836ad70da627cd7f918ee29e5673952f0d9c2ce'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,head
tree=api('git/commits/'+head)['tree']['sha']
files=[{'path':f'locales/sv-SE/{n}.json','mode':'100644','type':'blob','content':(p/f'{n}-sv-SE.json').read_text()} for n in ['common','chat']]
newtree=api('git/trees','POST',{'base_tree':tree,'tree':files})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): correct Swedish chat and workspace labels','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
