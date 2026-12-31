"""Publish the verified Organic Maps merge without rewriting the PR branch."""
from pathlib import Path
import subprocess,json,base64,hashlib,time
r=Path(__file__).resolve().parent;w=r.parent/'organicmaps-merge-work-20261231'
refs=json.loads((r/'refs.json').read_text())
def api(path,method='GET',data=None):
 cmd=['gh','api','--method',method,path]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
def check():
 pr=api('repos/organicmaps/organicmaps/pulls/14218')
 base=api('repos/organicmaps/organicmaps/branches/'+pr['base']['ref'])['commit']['sha']
 assert pr['state']=='open' and pr['head']['sha']==refs['head'] and base==refs['base'],'PR or base changed'
 return pr
check()
base_tree=api('repos/yeager/organicmaps/git/commits/'+refs['base'])['tree']['sha']
entries=[]
for path,file in [('data/strings/strings.txt','resolved-strings.txt'),('qt/translations/sv/organicmaps.ts','resolved.ts')]:
 data=(w/file).read_bytes()
 blob=api('repos/yeager/organicmaps/git/blobs','POST',{'content':base64.b64encode(data).decode(),'encoding':'base64'})['sha']
 expected=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 assert blob==expected
 entries.append({'path':path,'mode':'100644','type':'blob','sha':blob})
tree=api('repos/yeager/organicmaps/git/trees','POST',{'base_tree':base_tree,'tree':entries})['sha']
check()
commit=api('repos/yeager/organicmaps/git/commits','POST',{'message':'Merge upstream and retain Swedish map translations','tree':tree,'parents':[refs['head'],refs['base']]})['sha']
pr=check()
api('repos/yeager/organicmaps/git/refs/heads/'+pr['head']['ref'],'PATCH',{'sha':commit,'force':False})
for _ in range(10):
 time.sleep(2);pr=api('repos/organicmaps/organicmaps/pulls/14218')
 if pr['head']['sha']==commit:break
else:raise RuntimeError('PR readback not confirmed')
result={'commit':commit,'tree':tree,'head_verified':pr['head']['sha'],'mergeable':pr.get('mergeable'),'url':pr['html_url']}
(r/'result.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
