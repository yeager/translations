import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/mutt'
branch='update-swedish-po-20261204'
expected='bf94f71641500f2a326da6086e49e97d7b68ed88'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,('Branch changed',head)
tree=api('git/commits/'+head)['tree']['sha']
newtree=api('git/trees','POST',{'base_tree':tree,'tree':[{'path':'po/sv.po','mode':'100644','type':'blob','content':(p/'sv.po').read_text()}]})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): align Swedish menu shortcuts with prompts','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
