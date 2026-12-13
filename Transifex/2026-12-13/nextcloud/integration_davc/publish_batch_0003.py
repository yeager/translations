import base64,json,subprocess
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/Github/translations');D=ROOT/'Transifex/2026-12-13/nextcloud/integration_davc'
NOTE='\n\n`integration_davc` (Nextcloud) slutförd: 121/121 rader radgranskade i tre batcher; 18 korrigeringar skickade och readback-verifierade. Färsk avstämning: 0 tomma mål, saknade ID:n eller avvikelser i granskade källor och mål. `msgfmt`, `l10n-lint` och `svlang` passerade utan fel. Den godkända exempeladressen `example.com` återges som `exempel.se`. Nästa resurs enligt Transifex API: `integration_discourse`. Shattered Pixel Dungeon förblir pausat och lämnas orört. Shattered Pixel Dungeon förblir pausat och lämnas orört.\n'
def gh(endpoint,method='GET',body=None):
 args=['gh','api']
 if method!='GET':args+=['--method',method]
 args += [endpoint]
 if body is not None:args+=['--input','-']
 p=subprocess.run(args,input=(json.dumps(body,ensure_ascii=False) if body is not None else None),text=True,capture_output=True)
 if p.returncode:raise RuntimeError('gh api failed: '+p.stderr[-1000:])
 return json.loads(p.stdout) if p.stdout.strip() else None
repo='yeager/translations';plan=gh(f'repos/{repo}/contents/Transifex/PLAN.md?ref=main');text=base64.b64decode(plan['content']).decode()
if '`integration_davc` (Nextcloud) batch 1:' not in text:text=text.rstrip()+NOTE
changes={'Transifex/PLAN.md':text.encode()}
for f in sorted(D.iterdir()):
 if f.is_file():changes[f.relative_to(ROOT).as_posix()]=f.read_bytes()
inv=ROOT/'Transifex/2026-12-13/nextcloud/nextcloud-resource-inventory.json'
if inv.exists():changes[inv.relative_to(ROOT).as_posix()]=inv.read_bytes()
ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');tree=[]
for path,content in changes.items():
 blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(content).decode(),'encoding':'base64'})
 tree.append({'path':path,'mode':'100644','type':'blob','sha':blob['sha']})
newtree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':tree});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Complete Nextcloud DAV Connector review','tree':newtree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'paths':sorted(changes)},ensure_ascii=False))
tmx=ROOT/'tools/swedish-tm/sv-transifex-nextcloud.tmx';repo='yeager/swedish-tm';ref=gh(f'repos/{repo}/git/ref/heads/main');parent=ref['object']['sha'];commit=gh(f'repos/{repo}/git/commits/{parent}');blob=gh(f'repos/{repo}/git/blobs','POST',{'content':base64.b64encode(tmx.read_bytes()).decode(),'encoding':'base64'});tree=gh(f'repos/{repo}/git/trees','POST',{'base_tree':commit['tree']['sha'],'tree':[{'path':'sv-transifex-nextcloud.tmx','mode':'100644','type':'blob','sha':blob['sha']}]});newcommit=gh(f'repos/{repo}/git/commits','POST',{'message':'Update reviewed Nextcloud translation memory','tree':tree['sha'],'parents':[parent]});gh(f'repos/{repo}/git/refs/heads/main','PATCH',{'sha':newcommit['sha'],'force':False});print(json.dumps({'repo':repo,'branch':'main','commit':newcommit['sha'],'file':'sv-transifex-nextcloud.tmx'},ensure_ascii=False))
