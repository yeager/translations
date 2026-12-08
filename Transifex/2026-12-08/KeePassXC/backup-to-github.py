import base64, json, pathlib, subprocess, requests, hashlib
ROOT=pathlib.Path(__file__).parent;REPO='yeager/translations';BRANCH='main';DEST='Transifex/2026-12-08/KeePassXC';RESULT=ROOT/'github-backup-result.json'
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name!='github-backup-result.json')
tok=subprocess.check_output(['gh','auth','token'],text=True).strip();s=requests.Session();s.headers.update({'Authorization':'Bearer '+tok,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'});api='https://api.github.com'
r=s.get(f'{api}/repos/{REPO}/git/ref/heads/{BRANCH}',timeout=60);r.raise_for_status();parent=r.json()['object']['sha'];c=s.get(f'{api}/repos/{REPO}/git/commits/{parent}',timeout=60);c.raise_for_status();base_tree=c.json()['tree']['sha']
def remote_files(commit):
 c=s.get(f'{api}/repos/{REPO}/git/commits/{commit}',timeout=60);c.raise_for_status();tree_sha=c.json()['tree']['sha']
 for name in DEST.split('/'):
  q=s.get(f'{api}/repos/{REPO}/git/trees/{tree_sha}',timeout=60);q.raise_for_status();found=next((x for x in q.json()['tree'] if x['path']==name and x['type']=='tree'),None)
  if not found:return {}
  tree_sha=found['sha']
 q=s.get(f'{api}/repos/{REPO}/git/trees/{tree_sha}',params={'recursive':'1'},timeout=120);q.raise_for_status();assert not q.json().get('truncated'),'Destination tree is truncated'
 return {DEST+'/'+x['path']:x['sha'] for x in q.json()['tree'] if x['type']=='blob'}
expected={}
for p in files:
 rel=p.relative_to(ROOT).as_posix();raw=p.read_bytes();expected[f'{DEST}/{rel}']=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
remote=remote_files(parent);entries=[]
for p in files:
 rel=p.relative_to(ROOT).as_posix();path=f'{DEST}/{rel}';raw=p.read_bytes();blob=expected[path]
 if remote.get(path)==blob:continue
 b=s.post(f'{api}/repos/{REPO}/git/blobs',json={'content':base64.b64encode(raw).decode(),'encoding':'base64'},timeout=180);b.raise_for_status();assert b.json()['sha']==blob,rel;entries.append({'path':path,'mode':'100644','type':'blob','sha':b.json()['sha']})
if entries:
 t=s.post(f'{api}/repos/{REPO}/git/trees',json={'base_tree':base_tree,'tree':entries},timeout=180);t.raise_for_status();cm=s.post(f'{api}/repos/{REPO}/git/commits',json={'message':'Back up KeePassXC Swedish review progress','tree':t.json()['sha'],'parents':[parent]},timeout=120);cm.raise_for_status();u=s.patch(f'{api}/repos/{REPO}/git/refs/heads/{BRANCH}',json={'sha':cm.json()['sha'],'force':False},timeout=120);u.raise_for_status();commit=cm.json()['sha']
else:commit=parent
remote=remote_files(commit)
missing=[path for path,sha in expected.items() if remote.get(path)!=sha]
assert not missing,missing[:10]
manifest=[]
for p in files:
 rel=p.relative_to(ROOT).as_posix();raw=p.read_bytes();manifest.append({'path':rel,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'git_blob_sha':expected[f'{DEST}/{rel}']})
out={'repository':REPO,'branch':BRANCH,'commit':commit,'files':len(manifest),'updated_files':len(entries),'all_byte_identical':True,'manifest':manifest};RESULT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='manifest'},ensure_ascii=False))
