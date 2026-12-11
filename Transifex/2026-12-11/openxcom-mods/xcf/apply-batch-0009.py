import json, os, pathlib, requests
from urllib.parse import urlparse
root=pathlib.Path(__file__).parent
rows=json.loads((root/'batch-0009-review.json').read_text())
env={k:v for line in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in line for k,v in [line.split('=',1)]}
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com'
# Preflight every candidate; avoid overwriting concurrent edits.
for row in rows:
 r=s.get(f"{base}/resource_translations/{row['translation_id']}",timeout=30); r.raise_for_status(); d=r.json()['data']; target=(d['attributes'].get('strings') or {}).get('other')
 if target not in (None,''):
  raise SystemExit(f"Preflight conflict for {row['key']}: target no longer blank")
print('preflight',len(rows),'all blank')
for i,row in enumerate(rows,1):
 payload={'data':{'id':row['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':row['reviewed_target']}}}}
 r=s.patch(f"{base}/resource_translations/{row['translation_id']}",json=payload,timeout=30)
 if r.status_code not in (200,202): raise SystemExit(f"PATCH {i} failed: {r.status_code} {r.text[:300]}")
print('patched',len(rows))
read=[]
for row in rows:
 r=s.get(f"{base}/resource_translations/{row['translation_id']}",timeout=30); r.raise_for_status(); d=r.json()['data']; actual=(d['attributes'].get('strings') or {}).get('other')
 read.append({'translation_id':row['translation_id'],'key':row['key'],'expected':row['reviewed_target'],'actual':actual,'match':actual==row['reviewed_target']})
if not all(x['match'] for x in read): raise SystemExit('Readback mismatch')
(root/'batch-0009-api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
# Attempt Transifex review state; account may lack reviewer rights.
review={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]}
r=s.patch(base+'/resource_translations',json=review,timeout=30)
(root/'batch-0009-review-flag-result.json').write_text(json.dumps({'status_code':r.status_code,'response':r.text[:2000]},ensure_ascii=False,indent=2)+'\n')
print('readback',len(read),'review_flag_http',r.status_code)
