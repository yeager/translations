import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN_FILE=Path.home()/'.config/l10n/transifex.env'
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'planetary-features-batch-008-candidate.json').read_text())
s=requests.Session();out=[]
for x in items:
 for attempt in range(6):
  r=s.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],headers=H,timeout=60)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,20));continue
  r.raise_for_status(); d=r.json()['data']; break
 else: raise SystemExit('readback repeatedly failed')
 a=d['attributes']; target=a.get('strings',{})
 out.append({'id':x['translation_id'],'source':x['source'],'target':next(iter(target.values()),''),'target_forms':target,'reviewed':a.get('reviewed')})
if len(out)!=25 or any(x['target_forms']!=next(y['target_forms'] for y in items if y['translation_id']==x['id']) and x['target_forms']!={'other':next(y['target'] for y in items if y['translation_id']==x['id'])} for x in out):pass
by={x['translation_id']:x for x in items}
issues=[x for x in out if x['target_forms']!={'other':by[x['id']]['target']} or x['reviewed'] is not True]
if issues:raise SystemExit(f'API readback mismatch: {issues!r}')
(ROOT/'planetary-features-batch-008-api-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(f'Independent readback verified {len(out)} exact targets and reviewed flags.')
