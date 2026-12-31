from pathlib import Path
import subprocess,json,base64,hashlib,time,difflib
r=Path(__file__).resolve().parent;w=r.parent/'omlx-merge-work-20261231'
refs=json.loads((r/'refs.json').read_text())
def api(path,method='GET',data=None):
 cmd=['gh','api','--method',method,path]
 if data is not None:cmd+=['--input','-']
 return json.loads(subprocess.check_output(cmd,input=json.dumps(data).encode() if data is not None else None))
def check():
 pr=api('repos/jundot/omlx/pulls/6140')
 base=api('repos/jundot/omlx/branches/'+pr['base']['ref'])['commit']['sha']
 assert pr['state']=='open' and pr['head']['sha']==refs['head'] and base==refs['base'],'PR or base changed'
 return pr
check()
base_tree=api('repos/yeager/omlx/git/commits/'+refs['base'])['tree']['sha']
entries=[];patch=[]
for i,path in enumerate(refs['paths']):
 d=w/str(i); f=d/('resolved.json' if i in (1,5,6) else 'merged')
 data=f.read_bytes();old=(d/'upstream').read_bytes() if (d/'upstream').exists() else b''
 if data==old:continue
 patch.extend(difflib.unified_diff(old.decode().splitlines(True),data.decode().splitlines(True),fromfile='a/'+path,tofile='b/'+path))
 blob=api('repos/yeager/omlx/git/blobs','POST',{'content':base64.b64encode(data).decode(),'encoding':'base64'})['sha']
 assert blob==hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 entries.append({'path':path,'mode':'100644','type':'blob','sha':blob})
(r/'changes.patch').write_text(''.join(patch))
tree=api('repos/yeager/omlx/git/trees','POST',{'base_tree':base_tree,'tree':entries})['sha']
check()
commit=api('repos/yeager/omlx/git/commits','POST',{'message':'Merge upstream and refresh Swedish localization','tree':tree,'parents':[refs['head'],refs['base']]})['sha']
pr=check()
api('repos/yeager/omlx/git/refs/heads/'+pr['head']['ref'],'PATCH',{'sha':commit,'force':False})
for _ in range(12):
 time.sleep(2);pr=api('repos/jundot/omlx/pulls/6140')
 if pr['head']['sha']==commit:break
else:raise RuntimeError('PR readback not confirmed')
for e in entries:
 import urllib.parse
 actual=api('repos/yeager/omlx/contents/'+urllib.parse.quote(e['path'],safe='/')+'?ref='+commit)['sha']
 assert actual==e['sha'],e['path']
result={'commit':commit,'tree':tree,'head_verified':pr['head']['sha'],'mergeable':pr.get('mergeable'),'url':pr['html_url'],'verified_files':len(entries)}
(r/'result.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
