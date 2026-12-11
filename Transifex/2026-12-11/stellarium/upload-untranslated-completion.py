import json,time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'; H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
items=json.loads((ROOT/'untranslated-completion-2026-12-11-candidate.json').read_text()); s=requests.Session()
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
 if not (a.get('reviewed') is False and not a.get('strings')) and not (a.get('reviewed') is True and a.get('strings',{}).get('other')==x['target']):
  raise SystemExit(f'Concurrent change: {x["key"]!r}; reviewed={a.get("reviewed")}; target={a.get("strings")!r}')
print('Preflight passed:',len(items),'rows unchanged or already exact.')
response=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('reviewed') is True and a.get('strings',{}).get('other')==x['target']:
  response.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['key'],'target':x['target'],'reviewed':True});continue
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 r=s.patch(BASE+'/resource_translations/'+x['translation_id'],headers={**H,'Content-Type':'application/vnd.api+json'},json=body,timeout=90)
 if r.status_code==429 or r.status_code>=500:
  time.sleep(2);r=s.patch(BASE+'/resource_translations/'+x['translation_id'],headers={**H,'Content-Type':'application/vnd.api+json'},json=body,timeout=90)
 r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('strings',{}).get('other')!=x['target'] or a.get('reviewed') is not True:raise SystemExit('PATCH response mismatch')
 response.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['key'],'target':x['target'],'reviewed':True})
(ROOT/'untranslated-completion-2026-12-11-api-response.json').write_text(json.dumps(response,ensure_ascii=False,indent=2)+'\n')
readback=[]
for x in items:
 r=s.get(BASE+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];target=a.get('strings',{}).get('other')
 if target!=x['target'] or a.get('reviewed') is not True:raise SystemExit(f'Readback mismatch: {x["key"]!r}; reviewed={a.get("reviewed")}')
 readback.append({'translation_id':x['translation_id'],'resource':x['resource'],'source':x['key'],'target':target,'reviewed':True})
(ROOT/'untranslated-completion-2026-12-11-api-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
print('Verified exact text and reviewed=true by independent GET for',len(readback),'rows.')
