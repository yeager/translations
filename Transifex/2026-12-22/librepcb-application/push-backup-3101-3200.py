import base64,json,subprocess
from pathlib import Path
import requests
D=Path(__file__).parent;repo='yeager/translations';branch='main';base='https://api.github.com';token=subprocess.check_output(['gh','auth','token'],text=True).strip();s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'})
def api(method,path,**kw):
 r=s.request(method,base+path,timeout=180,**kw)
 if not r.ok:raise RuntimeError(f'{method} {path}: {r.status_code} {r.text[:1000]}')
 return r.json()
ref=api('GET',f'/repos/{repo}/git/ref/heads/{branch}');parent=ref['object']['sha'];commit=api('GET',f'/repos/{repo}/git/commits/{parent}')
want={'README.md','line-review-progress.json','line-review-3101-3200.tsv','corrections-batch-3101-3200-proposed.json','corrections-batch-3101-3200-readback.json','corrections-batch-3101-3200-receipt.json','corrections-proposed.json','corrections-readback.json','review-3101-3200.py','review-3101-3200.po','targets-3101-3200.txt','targets-visible-3101-3200.txt','msgfmt-3101-3200.txt','l10n-lint-3101-3200.txt','svlang-anglicisms-3101-3200.txt','svlang-writing-punctuation-3101-3200.txt','svlang-writing-3101-3200.txt','svlang-consistency-3101-3200.txt','hunspell-3101-3200-unknown.txt','punctuation-3101-3200.json','repeated-letters-3101-3200.json','rows-live.json','translations-live.json','backup-manifest.json','backup-manifest-3101-3200-sha256.json','push-backup-3101-3200.py'}
entries=[]
for name in sorted(want):
 data=(D/name).read_bytes();blob=api('POST',f'/repos/{repo}/git/blobs',json={'content':base64.b64encode(data).decode('ascii'),'encoding':'base64'});entries.append({'path':f'Transifex/2026-12-22/librepcb-application/{name}','mode':'100644','type':'blob','sha':blob['sha']})
tree=api('POST',f'/repos/{repo}/git/trees',json={'base_tree':commit['tree']['sha'],'tree':entries});newcommit=api('POST',f'/repos/{repo}/git/commits',json={'message':'Save LibrePCB Swedish review rows 3101-3200','tree':tree['sha'],'parents':[parent]});api('PATCH',f'/repos/{repo}/git/refs/heads/main',json={'sha':newcommit['sha'],'force':False});verify=api('GET',f'/repos/{repo}/git/ref/heads/main')
if verify['object']['sha']!=newcommit['sha']:raise SystemExit('main ref verification failed')
for name in ('line-review-progress.json','line-review-3101-3200.tsv','corrections-batch-3101-3200-readback.json','backup-manifest-3101-3200-sha256.json'):
 x=api('GET',f'/repos/{repo}/contents/Transifex/2026-12-22/librepcb-application/{name}?ref=main')
 if base64.b64decode(x['content'])!=(D/name).read_bytes():raise SystemExit('content readback mismatch for '+name)
print(json.dumps({'branch':'main','commit':newcommit['sha'],'files':len(entries),'verified_remote_files':4},ensure_ascii=False))
