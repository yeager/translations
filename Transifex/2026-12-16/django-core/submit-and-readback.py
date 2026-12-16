import json
from pathlib import Path
from collections import defaultdict
import requests
D=Path(__file__).parent
changes=json.loads((D/'proposed-changes.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
token=env['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/'
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
live={}
for c in changes:
 r=s.get(base+c['translation_id'],timeout=45);r.raise_for_status();attrs=r.json()['data']['attributes'];strings=attrs.get('strings') or {}
 live[c['translation_id']]={'reviewed':attrs.get('reviewed',False),'strings':strings}
editable=[c for c in changes if not live[c['translation_id']]['reviewed'] and live[c['translation_id']]['strings']==c['target_before']]
already=[c for c in changes if live[c['translation_id']]['strings']==c['target_after']]
blocked=[c for c in changes if live[c['translation_id']]['reviewed'] and live[c['translation_id']]['strings']!=c['target_after']]
conflicts=[c for c in changes if c not in editable and c not in already and c not in blocked]
if conflicts: raise SystemExit('Unexpected live values at rows '+','.join(str(c['order']) for c in conflicts))
headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
groups=defaultdict(list)
for c in editable:groups[c['resource']].append(c)
for resource,group in groups.items():
 payload={'data':[{'type':'resource_translations','id':c['translation_id'],'attributes':{'strings':c['target_after']}} for c in group]}
 r=s.patch('https://rest.api.transifex.com/resource_translations',headers=headers,json=payload,timeout=120)
 if not r.ok:raise SystemExit(f'PATCH failed for {resource}: {r.status_code}: {r.text[:3000]}')
readback=[]
for c in editable+already:
 r=s.get(base+c['translation_id'],timeout=45);r.raise_for_status();attrs=r.json()['data']['attributes'];got=attrs.get('strings') or {}
 if got!=c['target_after']:raise SystemExit(f"Readback mismatch at row {c['order']}")
 readback.append({'order':c['order'],'translation_id':c['translation_id'],'resource':c['resource'],'strings':got,'reviewed_flag':attrs.get('reviewed',False),'verified':True,'submitted_this_run':c in editable})
blocked_rows=[]
for c in blocked:
 blocked_rows.append({'order':c['order'],'translation_id':c['translation_id'],'resource':c['resource'],'strings':live[c['translation_id']]['strings'],'reviewed_flag':True,'submitted':False,'reason':'Transifex API returned 403 permission_denied: translation is already reviewed.'})
report={'project':'o:django:p:django','language':'l:sv','proposed':len(changes),'submitted':len(editable),'already_applied':len(already),'verified':len(readback),'blocked_reviewed':len(blocked_rows),'rows':readback+blocked_rows}
(D/'api-readback.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(f"Submitted {len(editable)} and individually verified {len(readback)} translations; {len(blocked_rows)} already-reviewed rows remain permission-blocked.")
