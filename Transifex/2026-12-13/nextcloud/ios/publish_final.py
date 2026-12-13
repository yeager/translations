import base64,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor,as_completed
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/Github/translations');BASE=ROOT/'Transifex/2026-12-13/nextcloud';IOS=BASE/'ios'
def gh(endpoint,method='GET',body=None):
 args=['gh','api']
 if method!='GET':args+=['--method',method]
 args += [endpoint]
 if body is not None:args+=['--input','-']
 p=subprocess.run(args,input=(json.dumps(body,ensure_ascii=False) if body is not None else None),text=True,capture_output=True)
 if p.returncode:raise RuntimeError('gh api failed: '+p.stderr[-1200:])
 return json.loads(p.stdout) if p.stdout.strip() else None
repo='yeager/translations';planpath='Transifex/PLAN.md';planobj=gh(f'repos/{repo}/contents/{planpath}?ref=main');plan=base64.b64decode(planobj['content']).decode()
note='`ios` (Nextcloud) granskad 2026-12-13: 817/817 rader radgranskade. 35 tomma mål rättades 2026-12-12; 165 ändringar skickades under denna granskning, inklusive 3 engelska mål som hade markerats översatta. Slutkontroll: 0 tomma mål, saknade ID:n eller skillnader. Reviewer-/proofread-flaggor orörda. `msgfmt`, `svlang` och `l10n-lint` godkända. Nästa resurs i API-inventeringen: `ios-info`. Shattered Pixel Dungeon förblir pausat.'
newplan=re.sub(r'`ios` \(Nextcloud\) pågående 2026-12-13:[^\n]*',note,plan)
if newplan==plan and '`ios` (Nextcloud) granskad 2026-12-13:' not in plan:newplan=plan.rstrip()+'\n\n'+note+'\n'
# Record the independently verified repair of all generated TMX files.
repair='TMX-formatkontroll 2026-12-13: 45 Nextcloud-TMX-filer reparerade (7 876 segment flyttade in i sina TU-enheter); 124 filer och den aggregerade filen valideras utan fel.'
if repair not in newplan:newplan=newplan.rstrip()+'\n\n'+repair+'\n'
changes={planpath:newplan.encode()}
for p in BASE.rglob('*.tmx'):changes[p.relative_to(ROOT).as_posix()]=p.read_bytes()
for p in IOS.iterdir():
 if p.is_file():changes[p.relative_to(ROOT).as_posix()]=p.read_bytes()
ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}')
def make_blob(item):
 path,data=item
 b=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(data).decode(),'encoding':'base64'})
 return {'path':path,'mode':'100644','type':'blob','sha':b['sha']}
tree=[]
with ThreadPoolExecutor(max_workers=4) as pool:
 futures=[pool.submit(make_blob,x) for x in changes.items()]
 for f in as_completed(futures):tree.append(f.result())
newtree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':tree});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Complete Nextcloud iOS review and repair TMX structure','tree':newtree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'paths':len(changes),'tmx_files':sum(p.suffix=='.tmx' for p in (IOS.iterdir()))+sum(1 for _ in BASE.rglob('*.tmx'))},ensure_ascii=False))
tmx=ROOT/'tools/swedish-tm/sv-transifex-nextcloud.tmx';repo='yeager/swedish-tm';ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(tmx.read_bytes()).decode(),'encoding':'base64'});tree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':[{'path':'sv-transifex-nextcloud.tmx','mode':'100644','type':'blob','sha':blob['sha']}]});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Repair and update reviewed Nextcloud TMX','tree':tree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'units':9644,'file':'sv-transifex-nextcloud.tmx'},ensure_ascii=False))
