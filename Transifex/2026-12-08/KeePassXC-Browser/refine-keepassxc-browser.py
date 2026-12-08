import json,requests
from pathlib import Path
base=Path(__file__).parent
fix={
'KeePassXC-Browser has not yet connected to KeePassXC but has been configured using the identifier: $1':'KeePassXC-Browser har konfigurerats med identifieraren: $1 men har ännu inte anslutit till KeePassXC',
' Configure shortcuts':' Konfigurera tangentbordsgenvägar',
'Clear credentials from non-active tabs after (seconds, 0-3600).':'Rensa inloggningsuppgifter från inaktiva flikar efter (sekunder, 0–3 600).',
'You are running KeePassXC version: $1':'Du använder KeePassXC-version: $1',
'The extension requires KeePassXC version: $1. Earlier versions can cause unwanted behavior.':'Tillägget kräver KeePassXC-version: $1. Äldre versioner kan orsaka oönskat beteende.',
'Do you really want to remove the following identifier from the database list: $1?':'Vill du verkligen ta bort följande identifierare från databaslistan: $1?',
'Do you really want to remove the saved Custom Login Fields on the page: $1':'Vill du verkligen ta bort de sparade anpassade inloggningsfälten på sidan: $1?',
'Do you really want to remove the specified site from the list: $1':'Vill du verkligen ta bort den angivna webbplatsen från listan: $1?',
'Create new issue on GitHub.':'Skapa ett nytt ärende på GitHub.',
"Separate the group with slashes, for example: Group/ChildGroup.":'Separera gruppnivåer med snedstreck, till exempel: Grupp/Undergrupp.',
"When enabled, a failed or canceled request to KeePassXC will trigger the browser's own internal passkeys request. If disabled, connection to KeePassXC is required and canceled request will fail. Default: enabled.":"När alternativet är aktiverat utlöser en misslyckad eller avbruten begäran till KeePassXC webbläsarens egen inbyggda begäran om passnyckel. När alternativet är inaktiverat krävs en anslutning till KeePassXC, och en avbruten begäran misslyckas. Standard: aktiverat.",
}
all=[]
for slug in ['messagesjson','messagesjson_1']:
 D=base/slug;p=D/'rows.json';rows=json.loads(p.read_text());changes=[]
 for x in rows:
  if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];changes.append(x)
 p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'refinements.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');all.extend(changes);print(slug,'refined',len(changes))
T=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
for i in range(0,len(all),80):
 b=all[i:i+80];r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in b]},timeout=90);r.raise_for_status();print('PATCH',len(b),r.status_code)
(base/'refinements.json').write_text(json.dumps(all,ensure_ascii=False,indent=2)+'\n')
