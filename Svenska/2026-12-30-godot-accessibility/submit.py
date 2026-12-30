import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/godot-website'
branch='add-swedish-homepage'
expected='81dd497041d10969de5720b7cde4d6a1cad45297'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,('Branch changed',head)
tree=api('git/commits/'+head)['tree']['sha']
files=[('_i18n/en.yml','en.yml'),('_i18n/sv.yml','sv.yml'),('pages/home.html','home.html')]
newtree=api('git/trees','POST',{'base_tree':tree,'tree':[{'path':dst,'mode':'100644','type':'blob','content':(p/src).read_text()} for dst,src in files]})['sha']
commit=api('git/commits','POST',{'message':'fix(l10n): translate homepage tooltips and logo text','tree':newtree,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head
api(ref,'PATCH',{'sha':commit,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==commit
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':commit,'branch':branch},indent=2)+'\n')
print(commit)
