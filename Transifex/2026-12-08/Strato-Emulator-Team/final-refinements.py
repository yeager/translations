import json,requests
from pathlib import Path
D=Path(__file__).parent;p=D/'rows.json';rows=json.loads(p.read_text());fix={'Installing the GPU driver…':'Installerar GPU-drivrutinen…','On-Screen Controls will be shown':'Skärmkontroller visas','{fmt} provides a modern C++ string formatting API':'{fmt} tillhandahåller ett modernt C++-API för strängformatering','Boost provides high-quality implementations of containers and other convenience functions in C++':'Boost tillhandahåller högkvalitativa implementationer av behållare och andra praktiska funktioner i C++','Mbed TLS is used to decrypt AES-encrypted NCAs':'Mbed TLS används för att dekryptera AES-krypterade NCAs'};changes=[]
for x in rows:
 if x['reviewed'] or x['finalized']:continue
 if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];changes.append(x)
 if x['source'].startswith('Ryujinx has been used for reference throughout the project'):
  x['target_before']=x['target'];x['target']=r'Ryujinx har använts som referens genom hela projektet tack vare sina mycket precisa implementationer\n\n<b>Obs! Skyline bygger inte på Ryujinx</b>';changes.append(x)
 if x['source'].startswith('Skyline\'s shader compiler is a <b>fork</b>'):
  x['target_before']=x['target'];x['target']=r'Skylines shaderkompilator är en <b>förgrening</b> av <i>yuzu</i>:s shaderkompilator, med ändringar som är specifika för Skyline. Andra ändringar delas mellan projekten så att båda kan dra nytta av utvecklingen.\n\n<b>Obs!</b> Skyline får använda kompilatorn tack vare licensundantaget som <i>yuzu</i>-teamet har beviljat projektet';changes.append(x)
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'final-refinements.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in changes]},timeout=90);r.raise_for_status();print('PATCH',len(changes))
