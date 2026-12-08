import json,requests
from pathlib import Path
base=Path(__file__).parent
fix={
'Dismisses Basic HTTP Auth.':'Stänger dialogrutan för grundläggande HTTP-autentisering.',
'Cannot decrypt message.':'Det går inte att dekryptera meddelandet.',
'Effective domain is not a valid domain.':'Den effektiva domänen är ogiltig.',
'Credential ID provided in evalByCredential not found.':'Autentiseringsuppgifts-ID:t som angavs i evalByCredential hittades inte.',
'Choose submit button':'Välj knappen för att skicka formuläret',
'All settings will be reset to defaults. Are you sure?':'Alla inställningar återställs till standardvärdena. Är du säker?',
'Saving credentials':'Sparande av inloggningsuppgifter',
}
all=[]
T=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
for slug in ['messagesjson','messagesjson_1']:
 D=base/slug;p=D/'rows.json';rows=json.loads(p.read_text());changes=[]
 for x in rows:
  if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];changes.append(x)
 p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'quality-refinements.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');all.extend(changes);print(slug,'refined',len(changes))
 for i in range(0,len(changes),80):
  b=changes[i:i+80];r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in b]},timeout=90);r.raise_for_status();print('PATCH',len(b),r.status_code)
(base/'quality-refinements.json').write_text(json.dumps(all,ensure_ascii=False,indent=2)+'\n')
