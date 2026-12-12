import json, os, pathlib, requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
base=pathlib.Path(__file__).parent
rows=json.loads((base/'existing-audit-b054-review.json').read_text())
env={}
for line in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
    if '=' in line and not line.lstrip().startswith('#'):
        k,v=line.split('=',1); env[k.strip()]=v.strip().strip('"\'')
token=env['TRANSIFEX_TOKEN']
s=requests.Session(); s.headers.update({'Authorization':f'Bearer {token}','Content-Type':'application/vnd.api+json'})
retry=Retry(total=4,backoff_factor=1,status_forcelist=[429,500,502,503,504],allowed_methods=['GET','PATCH'])
s.mount('https://',HTTPAdapter(max_retries=retry))
api='https://rest.api.transifex.com'
# Preflight all current plural forms before writing anything.
live={}
for row in rows:
    r=s.get(f"{api}/resource_translations/{row['translation_id']}",timeout=60); r.raise_for_status()
    a=r.json()['data']['attributes']; live[row['translation_id']]=a
conflicts=[]
for row in rows:
    a=live[row['translation_id']]; forms=a.get('strings') or {}
    for form in ('one','other'):
        want=row['reviewed_target_forms'][form]
        got=forms.get(form)
        previous=(row.get('previous_target_forms') or {}).get(form)
        if got not in (want, previous): conflicts.append({'translation_id':row['translation_id'],'form':form,'live':got,'previous':previous,'reviewed':want})
if conflicts:
    (base/'existing-audit-b054-api-conflicts.json').write_text(json.dumps(conflicts,ensure_ascii=False,indent=2)+'\n')
    raise SystemExit(f'Preflight stopped: {len(conflicts)} unexpected live form(s); see conflict file')
for row in rows:
    forms=live[row['translation_id']].get('strings') or {}
    if any(forms.get(k)!=v for k,v in row['reviewed_target_forms'].items()):
        payload={'data':{'id':row['translation_id'],'type':'resource_translations','attributes':{'strings':row['reviewed_target_forms']}}}
        r=s.patch(f"{api}/resource_translations/{row['translation_id']}",json=payload,timeout=60); r.raise_for_status()
read=[]
for row in rows:
    r=s.get(f"{api}/resource_translations/{row['translation_id']}",timeout=60); r.raise_for_status()
    actual=(r.json()['data']['attributes'].get('strings') or {})
    read.append({'translation_id':row['translation_id'],'resource':row['resource'],'key':row['key'],'source_forms':row['source_forms'],'expected_forms':row['reviewed_target_forms'],'actual_forms':{k:actual.get(k) for k in ('one','other')},'match':all(actual.get(k)==v for k,v in row['reviewed_target_forms'].items())})
(base/'existing-audit-b054-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
# Attempt Transifex reviewer flag, recording actual outcome.
flag={'status_code':None,'response':None}
try:
    r=s.patch(f'{api}/resource_translations',json={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]},timeout=60)
    flag={'status_code':r.status_code,'response':r.text[:3000]}
except Exception as e: flag={'error':str(e)}
(base/'existing-audit-b054-review-flag-result.json').write_text(json.dumps(flag,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'preflight_rows':len(rows),'readback_rows':len(read),'all_forms_match':all(x['match'] for x in read),'review_flag_status':flag.get('status_code')},ensure_ascii=False))
