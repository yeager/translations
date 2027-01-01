from pathlib import Path
import subprocess,json,base64
r=Path(__file__).parent
repo='yeager/openclaw';base=(r/'base-sha.txt').read_text().strip()
def api(path,body=None,method=None):
 args=['gh','api',path]
 if method:args+=['--method',method]
 if body is not None:args+=['--input','-']
 return json.loads(subprocess.check_output(args,input=json.dumps(body).encode() if body is not None else None))
assert api('repos/openclaw/openclaw/commits/main')['sha']==base,'Upstream changed'
tree=api(f'repos/{repo}/git/commits/{base}')['tree']['sha']
out=[]
for branch,expected,dirs,msg in [
 ('l10n/sv-native-status-labels','49c651b8fa2b6db80de0c1ad9a93bb14aa170570',['199519-0','199519-1'],'Refresh Swedish native status labels on current catalogs'),
 ('l10n/sv-ui-core-labels','c695cdc4b84d403346285a1b04b5ccd102963b4e',['199526-0'],'Refresh Swedish UI translations on current catalog')]:
 ref='heads/'+branch
 assert api(f'repos/{repo}/git/ref/{ref}')['object']['sha']==expected
 entries=[]
 for d in dirs:
  path=(r/d/'path.txt').read_text().strip()
  blob=api(f'repos/{repo}/git/blobs',{'content':base64.b64encode((r/d/'candidate').read_bytes()).decode(),'encoding':'base64'})['sha']
  entries.append(dict(path=path,mode='100644',type='blob',sha=blob))
 t=api(f'repos/{repo}/git/trees',{'base_tree':tree,'tree':entries})['sha']
 commit=api(f'repos/{repo}/git/commits',{'message':msg,'tree':t,'parents':[base]})['sha']
 assert api(f'repos/{repo}/git/ref/{ref}')['object']['sha']==expected
 api(f'repos/{repo}/git/refs/{ref}',{'sha':commit,'force':True},'PATCH')
 assert api(f'repos/{repo}/git/ref/{ref}')['object']['sha']==commit
 out.append(dict(branch=branch,commit=commit,files=entries))
 (r/'publication.json').write_text(json.dumps(out,indent=2)+'\n')
 print(branch,commit,flush=True)
