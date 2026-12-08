import base64, json, pathlib, subprocess, requests, hashlib
ROOT=pathlib.Path(__file__).parent;REPO='yeager/translations';BRANCH='main';DEST='Transifex/2026-12-08/KeePassXC'
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name!='github-backup-result.json')
tok=subprocess.check_output(['gh','auth','token'],text=True).strip();s=requests.Session();s.headers.update({'Authorization':'Bearer '+tok,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'});api='https://api.github.com'
r=s.get(f'{api}/repos/{REPO}/git/ref/heads/{BRANCH}',timeout=60);r.raise_for_status();parent=r.json()['object']['sha'];c=s.get(f'{api}/repos/{REPO}/git/commits/{parent}',timeout=60);c.raise_for_status();base_tree=c.json()['tree']['sha'];entries=[]
for p in files:
 rel=p.relative_to(ROOT).as_posix();raw=p.read_bytes();b=s.post(f'{api}/repos/{REPO}/git/blobs',json={'content':base64.b64encode(raw).decode(),'encoding':'base64'},timeout=180);b.raise_for_status();entries.append({'path':f'{DEST}/{rel}','mode':'100644','type':'blob','sha':b.json()['sha']})
t=s.post(f'{api}/repos/{REPO}/git/trees',json={'base_tree':base_tree,'tree':entries},timeout=180);t.raise_for_status();cm=s.post(f'{api}/repos/{REPO}/git/commits',json={'message':'Back up KeePassXC Swedish review progress','tree':t.json()['sha'],'parents':[parent]},timeout=120);cm.raise_for_status();u=s.patch(f'{api}/repos/{REPO}/git/refs/heads/{BRANCH}',json={'sha':cm.json()['sha'],'force':False},timeout=120);u.raise_for_status()
verified=[]
for p in files:
 rel=p.relative_to(ROOT).as_posix();q=s.get(f'{api}/repos/{REPO}/contents/{DEST}/{rel}',params={'ref':BRANCH},timeout=120);q.raise_for_status();j=q.json();raw=p.read_bytes();git_blob_sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 assert j.get('sha')==git_blob_sha,rel;verified.append({'path':rel,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'git_blob_sha':git_blob_sha})
out={'repository':REPO,'branch':BRANCH,'commit':cm.json()['sha'],'files':len(verified),'all_byte_identical':True,'manifest':verified};(ROOT/'github-backup-result.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='manifest'},ensure_ascii=False))
