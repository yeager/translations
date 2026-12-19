import base64,hashlib,json,pathlib,subprocess,time
D=pathlib.Path(__file__).parent
P=D/'archive-package-new-batch-038'
repo='yeager/translations'; branch='main'; prefix='Crowdin/QOwnNotes/2026-12-19/batch-038/'
def gh(args,payload=None):
    cmd=['gh','api',*args]
    if payload is not None: cmd+=['--input','-']
    r=subprocess.run(cmd,input=json.dumps(payload,ensure_ascii=False) if payload is not None else None,text=True,capture_output=True)
    if r.returncode: raise RuntimeError('gh api failed: '+r.stderr[-1000:])
    return json.loads(r.stdout)
files=sorted(x for x in P.rglob('*') if x.is_file())
remote_entries=[]
for i,path in enumerate(files,1):
    rel=prefix+path.relative_to(P).as_posix()
    raw=path.read_bytes(); blob=gh([f'repos/{repo}/git/blobs'],{'content':base64.b64encode(raw).decode('ascii'),'encoding':'base64'})
    local_sha=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    if blob.get('sha')!=local_sha: raise RuntimeError('created blob SHA mismatch: '+rel)
    remote_entries.append({'path':rel,'mode':'100644','type':'blob','sha':blob['sha']})
    print(f'blob {i}/{len(files)} {rel}',flush=True)
    if i<len(files): time.sleep(0.1)
last_error=None
for attempt in range(1,6):
    ref=gh([f'repos/{repo}/git/ref/heads/{branch}']); parent=ref['object']['sha']
    parent_commit=gh([f'repos/{repo}/git/commits/{parent}']); base_tree=parent_commit['tree']['sha']
    existing=gh([f'repos/{repo}/git/trees/{base_tree}?recursive=1'])
    if existing.get('truncated'): raise RuntimeError('main tree response was truncated; refusing write')
    paths={x['path'] for x in existing.get('tree',[])}
    conflicts=paths.intersection(x['path'] for x in remote_entries)
    if conflicts: raise RuntimeError('archive path already exists: '+sorted(conflicts)[0])
    tree=gh([f'repos/{repo}/git/trees'],{'base_tree':base_tree,'tree':remote_entries})
    if gh([f'repos/{repo}/git/ref/heads/{branch}'])['object']['sha'] != parent:
        print(f'main advanced during tree creation; retry {attempt}',flush=True); continue
    commit=gh([f'repos/{repo}/git/commits'],{'message':'Archive QOwnNotes Swedish localization batch 038','tree':tree['sha'],'parents':[parent]})
    try:
        updated=gh([f'repos/{repo}/git/refs/heads/{branch}'],{'sha':commit['sha'],'force':False})
    except RuntimeError as e:
        last_error=str(e)
        print(f'main advanced before ref update; retry {attempt}',flush=True); continue
    if updated['object']['sha']!=commit['sha']: raise RuntimeError('main ref did not advance to new commit')
    break
else: raise RuntimeError('could not safely fast-forward main after retries: '+str(last_error))
committed_tree=gh([f'repos/{repo}/git/trees/{commit["tree"]["sha"]}?recursive=1'])
if committed_tree.get('truncated'): raise RuntimeError('committed tree response truncated')
remote={x['path']:x['sha'] for x in committed_tree.get('tree',[])}
checks=[]
for entry in remote_entries:
    path=next(x for x in files if prefix+x.relative_to(P).as_posix()==entry['path']); raw=path.read_bytes()
    want=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(); got=remote.get(entry['path'])
    checks.append({'path':entry['path'],'localBlobSha':want,'remoteBlobSha':got,'verified':got==want})
if len(checks)!=len(files) or not all(x['verified'] for x in checks): raise RuntimeError('archive readback mismatch')
report={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'repository':repo,'branch':branch,'parent':parent,'commit':commit['sha'],'tree':commit['tree']['sha'],'fileCount':len(files),'readbackCount':len(checks),'allBlobsExact':True,'branchCreated':False,'pullRequestCreated':False,'checks':checks}
(D/'archive-readback-result-batch-038.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},ensure_ascii=False))
