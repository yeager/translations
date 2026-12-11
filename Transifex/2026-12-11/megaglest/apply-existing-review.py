import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'existing-review-proposal.json').read_text())
conf=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip() for x in conf.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};B='https://rest.api.transifex.com/';s=requests.Session()
prior=json.loads((D/'existing-review-readback.json').read_text()) if (D/'existing-review-readback.json').exists() else []
prior_targets={x['id']:x['readback'].get('other','') for x in prior}
pre=[]
for x in rows:
 r=s.get(B+'resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=a.get('strings') or {}
 if v.get('other','') not in (x['before'],x['target_forms'].get('other'),prior_targets.get(x['id'])):raise SystemExit('Live value changed since review snapshot: '+x['id'])
 pre.append({'id':x['id'],'resource':x['resource'],'before':v,'reviewed':a.get('reviewed')})
(D/'existing-review-preflight.json').write_text(json.dumps(pre,ensure_ascii=False,indent=2)+'\n')
changed=[x for x in rows if x['review_disposition']=='corrected']
headers={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
for resource in sorted({x['resource'] for x in changed}):
 group=[x for x in changed if x['resource']==resource]
 for i in range(0,len(group),50):
  part=group[i:i+50];r=s.patch(B+'resource_translations',headers=headers,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':x['target_forms']}} for x in part]},timeout=120);r.raise_for_status()
reads=[]
for x in rows:
 r=s.get(B+'resource_translations/'+x['id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];v=a.get('strings') or {}
 if v!=x['target_forms']:raise SystemExit('Readback mismatch '+x['id'])
 reads.append({'id':x['id'],'resource':x['resource'],'key':x['key'],'source':x['source'],'target':x['target_forms'],'readback':v,'review_disposition':x['review_disposition'],'reviewed':a.get('reviewed')})
(D/'existing-review-readback.json').write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':len(rows),'corrections_sent':len(changed),'confirmed_unchanged':len(rows)-len(changed),'exact_readbacks':len(reads),'review_flags_changed':False},ensure_ascii=False))
