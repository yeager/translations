import json,time,requests
from pathlib import Path
D=Path('/tmp/stellarium-core-work-20261211/batch-003'); token=''
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if line.startswith('TRANSIFEX_TOKEN='):token=line.split('=',1)[1].strip().strip('"\'')
assert token
H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};base='https://rest.api.transifex.com'
rows=json.loads((D/'candidates.json').read_text());result=[]
for i,x in enumerate(rows,1):
 for n in range(8):
  r=requests.get(base+'/resource_translations/'+x['translation_id'],headers=H,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**n,20));continue
  r.raise_for_status();break
 else:raise RuntimeError('preflight retry exhausted')
 a=r.json()['data']['attributes']; live=a.get('strings') or {}
 entry={'translation_id':x['translation_id'],'live':live,'expected':{'other':x['old_target']},'reviewed':a.get('reviewed')};result.append(entry)
 if live!={'other':x['old_target']} or a.get('reviewed') is not False:raise RuntimeError('Preflight conflict '+x['source']+': '+repr(entry))
 if i%10==0:print(f'preflight {i}/{len(rows)}',flush=True)
(D/'preflight.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('All 30 exact baseline strings remain unreviewed and unchanged.')
