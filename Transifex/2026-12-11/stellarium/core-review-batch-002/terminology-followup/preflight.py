import json,time,requests
from pathlib import Path
D=Path(__file__).parent; t=next(l.split('=',1)[1].strip().strip('"\'') for l in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if l.startswith('TRANSIFEX_TOKEN=')); H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}
rows=json.load(open(D/'candidates.json'));out=[]
for x in rows:
 r=requests.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];live=a.get('strings') or {}
 entry={'translation_id':x['translation_id'],'live':live,'expected':{'other':x['old_target']},'reviewed':a.get('reviewed')};out.append(entry)
 if live!={'other':x['old_target']} or a.get('reviewed') is not x['reviewed_before']:raise RuntimeError('preflight conflict: '+repr(entry))
(D/'preflight.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('All 4 targets and review flags match the snapshot.')
