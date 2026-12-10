import json,re
from pathlib import Path
import requests
D=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
BASE='https://rest.api.transifex.com/resource_translations'; rows=json.loads((D/'live.json').read_text())
edits={
 "Sorry. You're offline…please check your internet connection":"Tyvärr, du saknar internetanslutning. Kontrollera internetanslutningen.",
 '<b>{{num_posts}} Posts not Uploaded!</b><br/>The posts were not uploaded due to bad internet connection or you were offline. They will be automatically uploaded as soon as you connect to the internet':'<b>{{num_posts}} inlägg laddades inte upp!</b><br/>Inläggen kunde inte laddas upp på grund av en dålig internetanslutning eller för att du saknade internetanslutning. De laddas upp automatiskt så snart du åter har internetanslutning.'}
def tokens(s):
 return sorted(re.findall(r'\{\{[^{}]+\}\}|</?\w+\b[^>]*>|<br\s*/?>',s))
changes=[]
for src,target in edits.items():
 matches=[r for r in rows if r['source'].get('other')==src]
 if len(matches)!=2:raise RuntimeError(f'Expected two duplicate resource rows for {src[:60]!r}, got {len(matches)}')
 for row in matches:
  old=row['translation'].get('other','');rid=row['id']
  if tokens(src)!=tokens(target):raise RuntimeError(f'markup/placeholder mismatch for {rid}')
  q=requests.get(BASE+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes'];live=attrs.get('strings') or {}
  if live.get('other') not in (old,target):raise RuntimeError(f'Concurrent change at {rid}: {live!r}')
  if live.get('other')!=target:
   q=requests.patch(BASE+'/'+rid,headers=H,json={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':{'other':target}}}},timeout=60)
   if q.status_code not in (200,201,204):q.raise_for_status()
  q=requests.get(BASE+'/'+rid,headers=H,timeout=60);q.raise_for_status();after=q.json()['data']['attributes'].get('strings') or {}
  if after.get('other')!=target:raise RuntimeError(f'API readback failed at {rid}: {after!r}')
  row['translation']={'other':target}
  changes.append({'id':rid,'resource':row['resource'],'source':src,'before':old,'after':target,'placeholder_and_markup_check':True,'api_readback':True})
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(D/'readback.json').write_text(json.dumps([{'id':x['id'],'resource':x['resource'],'source':x['source'],'target':x['after'],'api_readback':True} for x in changes],ensure_ascii=False,indent=2)+'\n')
print('updated',len(changes),'duplicate API rows; all readback verified')
