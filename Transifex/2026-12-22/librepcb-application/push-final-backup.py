import base64,hashlib,json,subprocess
from pathlib import Path
import requests
D=Path(__file__).parent; repo='yeager/translations'; branch='main'; base='https://api.github.com'; prefix='Transifex/2026-12-22/librepcb-application/'
# Complete review snapshots and cumulative readbacks, plus final corrected blocks and QA.
names={
 'README.md','final-review-summary.md','line-review-progress.json','rows-live.json','source-strings.json','translations-live.json','resources.json','project.json','team-role.json',
 'corrections-proposed.json','corrections-readback.json','corrections-api-receipts.json','corrections-batch-101-200-proposed.json','corrections-batch-101-200-readback.json','line-review-0101-0200.tsv',
 'librepcb-complete-review.sv.po','librepcb-live-current.sv.po','sv-librepcb-application.tmx','prior-sv-librepcb-application.tmx','rebuild-final-artifacts.py',
 'msgfmt-full-final.txt','l10n-lint-full-final.txt','svlang-writing-full-final.txt','svlang-anglicisms-full-final.txt','svlang-consistency-full-final.txt','hunspell-full-final-unknown.txt','punctuation-full-review.json','qa-warning-review.json',
 'backup-manifest.json','backup-manifest-final-sha256.json',
}
for stem in ['3401-3500','3501-3605']:
 for pre in ['line-review-','corrections-batch-','review-','targets-','targets-visible-','msgfmt-','l10n-lint-','svlang-anglicisms-','svlang-writing-','svlang-writing-punctuation-','svlang-consistency-','hunspell-','punctuation-','repeated-letters-']:
  for suffix in (['.tsv'] if pre=='line-review-' else ['.json','-proposed.json','-readback.json','-receipt.json','.po','.txt','-unknown.txt']):
   x=pre+stem+suffix
   if (D/x).is_file(): names.add(x)
names.add('line-review-3401-3500.tsv'); names.add('line-review-3501-3605.tsv')
# Snapshot correction count and final block in the long-running manifest.
manifest=json.loads((D/'backup-manifest.json').read_text(encoding='utf-8')); manifest['latest_block']='3501-3605'; manifest['latest_block_verified_corrections']=19; manifest['total_reviewed_rows']=3605; manifest['total_verified_corrections']=928; manifest['status']='complete row-by-row review; 928 API readbacks verified'
manifest['files']=sorted(set(manifest.get('files',[]))|names)
(D/'backup-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Per-file checksums form a reviewable integrity manifest.
checks={n:hashlib.sha256((D/n).read_bytes()).hexdigest() for n in sorted(names) if (D/n).is_file() and n!='backup-manifest-final-sha256.json'}
(D/'backup-manifest-final-sha256.json').write_text(json.dumps({'project':'LibrePCB','date':'2026-12-23','files':checks},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
names.add('push-final-backup.py')
names.add('backup-manifest-final-sha256.json')
token=subprocess.check_output(['gh','auth','token'],text=True).strip(); s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'})
def api(method,path,**kw):
 r=s.request(method,base+path,timeout=180,**kw)
 if not r.ok: raise RuntimeError(f'{method} {path}: {r.status_code} {r.text[:700]}')
 return r.json()
ref=api('GET',f'/repos/{repo}/git/ref/heads/{branch}'); parent=ref['object']['sha']; commit=api('GET',f'/repos/{repo}/git/commits/{parent}'); tree_entries=[]; expected={}
for name in sorted(names):
 p=D/name
 if not p.is_file(): continue
 data=p.read_bytes(); blob=api('POST',f'/repos/{repo}/git/blobs',json={'content':base64.b64encode(data).decode('ascii'),'encoding':'base64'}); expected[name]=blob['sha']; tree_entries.append({'path':prefix+name,'mode':'100644','type':'blob','sha':blob['sha']}); print('prepared',name,len(data),flush=True)
tree=api('POST',f'/repos/{repo}/git/trees',json={'base_tree':commit['tree']['sha'],'tree':tree_entries})
new=api('POST',f'/repos/{repo}/git/commits',json={'message':'Save final LibrePCB Swedish review and QA','tree':tree['sha'],'parents':[parent]})
if api('GET',f'/repos/{repo}/git/ref/heads/{branch}')['object']['sha']!=parent: raise SystemExit('main changed during upload; refusing update')
api('PATCH',f'/repos/{repo}/git/refs/heads/{branch}',json={'sha':new['sha'],'force':False})
assert api('GET',f'/repos/{repo}/git/ref/heads/{branch}')['object']['sha']==new['sha']
verified=[]
for name in ['README.md','final-review-summary.md','line-review-progress.json','corrections-readback.json','rows-live.json','librepcb-complete-review.sv.po','sv-librepcb-application.tmx','backup-manifest-final-sha256.json']:
 x=api('GET',f'/repos/{repo}/contents/{prefix}{name}?ref={branch}')
 if x['sha']!=expected[name]: raise SystemExit('remote blob SHA mismatch '+name)
 verified.append(name)
print(json.dumps({'repo':repo,'branch':branch,'commit':new['sha'],'files':len(tree_entries),'verified_remote_files':verified},ensure_ascii=False))
