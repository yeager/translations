import json,subprocess
from pathlib import Path
p=Path(__file__).parent
repo='yeager/ComfyUI_frontend'
branch='translation/add-swedish-locale'
expected='c139b6f1cdb83c6021d61df123e7e5cb0ab4ddcd'
def api(path,method='GET',data=None):
 cmd=['gh','api',f'repos/{repo}/{path}','--method',method]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
ref='git/refs/heads/'+branch
head=api('git/ref/heads/'+branch)['object']['sha']
assert head==expected,('Branch changed',head)
base=api('git/commits/'+head)['tree']['sha']
tree=[{'path':f'src/locales/sv/{name}.json','mode':'100644','type':'blob','content':(p/f'sv-{name}.json').read_text()} for name in ['main','settings','commands']]
t=api('git/trees','POST',{'base_tree':base,'tree':tree})['sha']
c=api('git/commits','POST',{'message':'fix(i18n): complete Swedish settings and command labels','tree':t,'parents':[head]})['sha']
assert api('git/ref/heads/'+branch)['object']['sha']==head,'Branch changed before update'
api(ref,'PATCH',{'sha':c,'force':False})
assert api('git/ref/heads/'+branch)['object']['sha']==c
(p/'submission.json').write_text(json.dumps({'previous':head,'commit':c,'branch':branch},indent=2)+'\n')
print(c)
