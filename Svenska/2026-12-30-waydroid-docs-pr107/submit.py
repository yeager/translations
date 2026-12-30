import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/docs';branch='codex/waydroid-docs-sv'
expected='52a72b6e2a68615261c23288f5a5980436d222ef'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,head
tree=api('git/commits/'+head)['tree']['sha']
files=[{'path':str(f.relative_to(p/'changes')),'mode':'100644','type':'blob','content':f.read_text()} for f in (p/'changes').rglob('*.md')]
assert len(files)==2
newtree=api('git/trees','POST',{'base_tree':tree,'tree':files})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): repair Swedish build link and GPU terminology','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
