import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.loads((ROOT/'batch-0001-review.json').read_text(encoding='utf-8'))
token=next(x.split('=',1)[1].strip().strip('"\'') for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};rid='o:openxcom:p:openxcom-mods:r:xcf'
def req(method,url,**kw):
 hdr=kw.pop('headers',h)
 for attempt in range(8):
  r=s.request(method,url,headers=hdr,timeout=90,**kw)
  if r.status_code==429 or r.status_code>=500:time.sleep(min(2**attempt,30));continue
  return r
 raise RuntimeError(f'retries exhausted: {url}')
# Validate the candidate against the live API before writing.
for x in rows:
 r=req('GET',base+'/resource_translations/'+x['translation_id']);r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('reviewed') is not False or a.get('strings',{}).get('other','')!=x['original_target']:
  raise RuntimeError('preflight conflict: '+x['source'])
print('PRECHECK',len(rows),'rows unchanged and not reviewed')
# Save corrected target text first; reviewer permission is tested separately below.
updates=[x for x in rows if x['target']!=x['original_target']]
for x in updates:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 r=req('PATCH',base+'/resource_translations/'+x['translation_id'],headers={**h,'Content-Type':'application/vnd.api+json'},json=body);r.raise_for_status()
# Independent API readback for all reviewed rows.
read=[]
for x in rows:
 r=req('GET',base+'/resource_translations/'+x['translation_id']);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other','')
 if target!=x['target']:raise RuntimeError('target readback mismatch: '+x['source'])
 read.append({'translation_id':x['translation_id'],'source':x['source'],'target':target,'target_matches':True,'reviewed_before_flag':a.get('reviewed')})
# Mark the full manually reviewed set, then read status back even if permissions deny it.
flag_error=None
payload={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'reviewed':True}} for x in rows]}
r=req('PATCH',base+'/resource_translations',headers={**h,'Content-Type':'application/vnd.api+json;profile="bulk"'},json=payload)
if not r.ok:flag_error=f'HTTP {r.status_code}: {r.text[:300]}'
final=[]
for x,rec in zip(rows,read):
 r=req('GET',base+'/resource_translations/'+x['translation_id']);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other','')
 if target!=x['target']:raise RuntimeError('final readback mismatch: '+x['source'])
 final.append({**rec,'reviewed_after_flag':a.get('reviewed'),'manually_reviewed':True})
(ROOT/'batch-0001-readback.json').write_text(json.dumps(final,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
summary={'resource':rid,'rows_manually_reviewed':len(rows),'corrected_targets':len(updates),'targets_read_back':sum(x['target_matches'] for x in final),'transifex_reviewed_flags_true':sum(x['reviewed_after_flag'] is True for x in final),'review_flag_api_error':flag_error}
(ROOT/'batch-0001-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('RESULT',json.dumps(summary,ensure_ascii=False))
