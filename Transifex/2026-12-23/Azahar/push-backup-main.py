import base64,hashlib,json,subprocess
from pathlib import Path
import requests
D=Path(__file__).parent;repo='yeager/translations';branch='main';prefix='Transifex/2026-12-23/Azahar/';base='https://api.github.com'
files=sorted(p.name for p in D.iterdir() if p.is_file() and p.name not in {'backup-manifest.json','push-backup-main.py'})
manifest={'project':'Azahar','date':'2026-12-23','reviewed_rows':2494,'corrections_verified':10,'tmx_current_units':2495,'tmx_historical_only_units':1,'replaced_prior_tmx_units':5024,'files':{n:hashlib.sha256((D/n).read_bytes()).hexdigest() for n in files}}
(D/'backup-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
files=sorted(files+['backup-manifest.json','push-backup-main.py'])
token=subprocess.check_output(['gh','auth','token'],text=True).strip();s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'})
def api(method,path,**kw):
 r=s.request(method,base+path,timeout=180,**kw)
 if not r.ok:raise RuntimeError(f'{method} {path}: {r.status_code} {r.text[:700]}')
 return r.json()
ref=api('GET',f'/repos/{repo}/git/ref/heads/{branch}');parent=ref['object']['sha'];commit=api('GET',f'/repos/{repo}/git/commits/{parent}');entries=[];expected={}
for name in files:
 data=(D/name).read_bytes();blob=api('POST',f'/repos/{repo}/git/blobs',json={'content':base64.b64encode(data).decode('ascii'),'encoding':'base64'});expected[name]=blob['sha'];entries.append({'path':prefix+name,'mode':'100644','type':'blob','sha':blob['sha']});print('prepared',name,len(data),flush=True)
tree=api('POST',f'/repos/{repo}/git/trees',json={'base_tree':commit['tree']['sha'],'tree':entries});new=api('POST',f'/repos/{repo}/git/commits',json={'message':'Save Azahar Swedish review and QA','tree':tree['sha'],'parents':[parent]})
if api('GET',f'/repos/{repo}/git/ref/heads/{branch}')['object']['sha']!=parent:raise SystemExit('main changed during upload; refusing update')
api('PATCH',f'/repos/{repo}/git/refs/heads/{branch}',json={'sha':new['sha'],'force':False});assert api('GET',f'/repos/{repo}/git/ref/heads/{branch}')['object']['sha']==new['sha']
verified=[]
for name in ['README.md','final-review-summary.md','line-review-progress.json','corrections-readback.json','rows-live.json','azahar-live.sv.po','sv-azahar.tmx','backup-manifest.json']:
 remote=api('GET',f'/repos/{repo}/contents/{prefix}{name}?ref={branch}')
 if remote['sha']!=expected[name]:raise SystemExit('remote blob SHA mismatch '+name)
 verified.append(name)
print(json.dumps({'repo':repo,'branch':branch,'commit':new['sha'],'files':len(entries),'verified_remote_files':verified},ensure_ascii=False))
