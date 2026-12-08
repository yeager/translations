import json,requests
from pathlib import Path
D=Path(__file__).parent; p=D/'rows.json'; rows=json.loads(p.read_text()); fix={
'Replace existing backup?':'Ersätta befintlig säkerhetskopia?',
'Created backup at:':'Säkerhetskopia skapad:',
'Kodi will now restart to apply a small patch for your Kodi version.':'Kodi startar nu om för att installera en liten programfix för din version av Kodi.',
'The currently applied patch for Emby for Kodi is corrupted! Please post to the Emby for Kodi forums if this issue persists. This will need to be fixed as soon as possible.':'Den installerade programfixen för Emby for Kodi är skadad! Skriv i Emby for Kodi-forumet om problemet kvarstår. Det här behöver åtgärdas så snart som möjligt.',
'A patch has been applied!':'En programfix har installerats!',
'Restarting to apply the patch':'Startar om för att installera programfixen',
'Music database rescan patch':'Programfix för omskanning av musikdatabasen',
'Reset patch update':'Återställ uppdateringen av programfixen',
}
changes=[]
for x in rows:
 if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];changes.append(x)
# Preserve source's trailing space: UI appends a version number after this string.
for x in rows:
 if x['source']=='To avoid errors, please update Emby for Kodi to version: ' and not x['target'].endswith(' '): x['target_before']=x['target'];x['target']=x['target']+' ';changes.append(x)
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'refinements.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};payload={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in changes]};r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json=payload,timeout=90);r.raise_for_status();print('PATCH',len(changes),r.status_code)
