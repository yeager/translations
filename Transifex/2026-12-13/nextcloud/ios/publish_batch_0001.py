import base64,json,subprocess,re
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/Github/translations');D=ROOT/'Transifex/2026-12-13/nextcloud/ios'
def gh(endpoint,method='GET',body=None):
 args=['gh','api']
 if method!='GET':args+=['--method',method]
 args += [endpoint]
 if body is not None:args+=['--input','-']
 p=subprocess.run(args,input=(json.dumps(body,ensure_ascii=False) if body is not None else None),text=True,capture_output=True)
 if p.returncode:raise RuntimeError('gh api failed: '+p.stderr[-1000:])
 return json.loads(p.stdout) if p.stdout.strip() else None
repo='yeager/translations';planpath='Transifex/PLAN.md';plan=gh(f'repos/{repo}/contents/{planpath}?ref=main');text=base64.b64decode(plan['content']).decode()
note='`ios` (Nextcloud) pågående 2026-12-13: 35 tidigare tomma rader granskades och skickades 2026-12-12; batch 1–5 granskade ytterligare 500 rader och skickade 121 korrigeringar med API-readback. Sammanlagt 535/817 rader radgranskade, 156 mål tillagda eller korrigerade, 0 tomma live-mål. TMX uppdaterad i roten på `yeager/swedish-tm`. Fortsätt med batch 6. `integration_zulip` saknar GitHub-releaser; `integration_reddit`, `integration_replicate` och `integration_zammad` har senaste releaser äldre än 24 månader och `integration_tmdb`/`integration_watsonx` saknar releaser; dessa resurser lämnades orörda. Shattered Pixel Dungeon förblir pausat.'
text=re.sub(r'`ios` \(Nextcloud\) pågående 2026-12-13:[^\n]*',note,text)
changes={planpath:text.encode()}
for f in sorted(D.iterdir()):
 if f.is_file():changes[f.relative_to(ROOT).as_posix()]=f.read_bytes()
ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');tree=[]
for path,content in changes.items():
 blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(content).decode(),'encoding':'base64'});tree.append({'path':path,'mode':'100644','type':'blob','sha':blob['sha']})
newtree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':tree});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Review Nextcloud iOS translation batch 1','tree':newtree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'files':len(changes)},ensure_ascii=False))
tmx=ROOT/'tools/swedish-tm/sv-transifex-nextcloud.tmx';repo='yeager/swedish-tm';ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(tmx.read_bytes()).decode(),'encoding':'base64'});tree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':[{'path':'sv-transifex-nextcloud.tmx','mode':'100644','type':'blob','sha':blob['sha']}]});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Update reviewed Nextcloud translation memory','tree':tree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'file':'sv-transifex-nextcloud.tmx'},ensure_ascii=False))
