"""Publish the tested merge tree to the existing Godot localization PR."""
from pathlib import Path
import subprocess,json,time
r=Path(__file__).resolve().parent
repo=r.parent/'godot-merge-work-20261231'
j=json.loads((r/'tree.json').read_text())
def git(*args):
 return subprocess.check_output(['git','-C',str(repo),*args])
def api(path,method='GET',data=None):
 cmd=['gh','api','--method',method,path]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data,ensure_ascii=False).encode() if data is not None else None))
pr=api('repos/godotengine/godot-website/pulls/1480')
assert pr['state']=='open' and pr['head']['sha']==j['head'] and api('repos/godotengine/godot-website/branches/master')['commit']['sha']==j['base'],'PR changed; re-audit'
base=api('repos/yeager/godot-website/git/commits/'+j['base'])['tree']['sha']
paths=git('diff','--name-only','--no-renames',j['base'],j['tree']).decode().splitlines()
assert set(paths)=={'README.md','_i18n/en.yml','_i18n/sv.yml','assets/js/localize.js','pages/home.html'},paths
entries=[]
for path in paths:
 mode=git('ls-tree',j['tree'],path).decode().split()[0]
 assert mode=='100644'
 entries.append({'path':path,'mode':mode,'type':'blob','content':git('show',j['tree']+':'+path).decode()})
tree=api('repos/yeager/godot-website/git/trees','POST',{'base_tree':base,'tree':entries})['sha']
assert tree==j['tree'],('Tree mismatch',tree,j['tree'])
commit=api('repos/yeager/godot-website/git/commits','POST',{'message':'Merge upstream and retain Swedish homepage localization','tree':tree,'parents':[j['head'],j['base']]})['sha']
pr=api('repos/godotengine/godot-website/pulls/1480')
assert pr['head']['sha']==j['head'] and api('repos/godotengine/godot-website/branches/master')['commit']['sha']==j['base'],'PR changed before update'
api('repos/yeager/godot-website/git/refs/heads/add-swedish-homepage','PATCH',{'sha':commit,'force':False})
for _ in range(10):
 time.sleep(2);pr=api('repos/godotengine/godot-website/pulls/1480')
 if pr['head']['sha']==commit:break
else:raise RuntimeError('PR readback not confirmed')
result={'commit':commit,'tree':tree,'head_verified':pr['head']['sha'],'mergeable':pr.get('mergeable'),'url':pr['html_url']}
(r/'result.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
