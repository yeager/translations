import base64,json,subprocess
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
note='\n\n`ios` (Nextcloud) pågående 2026-12-13: 35 tidigare tomma rader granskades och skickades 2026-12-12; ytterligare batch 1 granskade 100 rader och skickade 13 korrigeringar med API-readback. Sammanlagt 135/817 rader radgranskade, 48 översättningar inskickade eller korrigerade, 0 tomma live-mål. TMX uppdaterad i roten på `yeager/swedish-tm`. Fortsätt med batch 2. `integration_zulip` saknar GitHub-releaser; `integration_reddit`, `integration_replicate` och `integration_zammad` har senaste releaser äldre än 24 månader och lämnades orörda. Shattered Pixel Dungeon förblir pausat.\n'
if '`ios` (Nextcloud) pågående 2026-12-13:' not in text:text=text.rstrip()+note
changes={planpath:text.encode()}
for f in sorted(D.iterdir()):
 if f.is_file():changes[f.relative_to(ROOT).as_posix()]=f.read_bytes()
ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');tree=[]
for path,content in changes.items():
 blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(content).decode(),'encoding':'base64'});tree.append({'path':path,'mode':'100644','type':'blob','sha':blob['sha']})
newtree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':tree});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Review Nextcloud iOS translation batch 1','tree':newtree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'files':len(changes)},ensure_ascii=False))
tmx=ROOT/'tools/swedish-tm/sv-transifex-nextcloud.tmx';repo='yeager/swedish-tm';ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(tmx.read_bytes()).decode(),'encoding':'base64'});tree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':[{'path':'sv-transifex-nextcloud.tmx','mode':'100644','type':'blob','sha':blob['sha']}]});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Update reviewed Nextcloud translation memory','tree':tree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'file':'sv-transifex-nextcloud.tmx'},ensure_ascii=False))
