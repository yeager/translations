import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/OpenBoard'
branch='sv-mainwindow-tools-20261113'
expected='86c39083fa3fd11a3f0c2e12e6e57c9628e3cc9e'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None: cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,head
tree=api('git/commits/'+head)['tree']['sha']
newtree=api('git/trees','POST',{'base_tree':tree,'tree':[{'path':'resources/i18n/OpenBoard_sv.ts','mode':'100644','type':'blob','content':(p/'sv.ts').read_text()}]})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): align Swedish background labels and complete palette context','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
