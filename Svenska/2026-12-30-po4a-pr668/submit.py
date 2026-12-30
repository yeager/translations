import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/po4a'
branch='swedish-translation-updates'
expected='dbcd454249579549aba9dc88859c30551009910f'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,('Branch changed',head)
tree=api('git/commits/'+head)['tree']['sha']
newtree=api('git/trees','POST',{'base_tree':tree,'tree':[{'path':'po/pod/sv.po','mode':'100644','type':'blob','content':(p/'sv.po').read_text()}]})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): refine Swedish documentation wording','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
