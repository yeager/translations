import json,time,requests
from pathlib import Path
D=Path(__file__).parent;t=next(l.split('=',1)[1].strip().strip('"\'') for l in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if l.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com'
rows=json.load(open(D/'candidates.json'));out=[]
for x in rows:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 r=requests.patch(base+'/resource_translations/'+x['translation_id'],headers=H,json=body,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
 if a.get('strings')!={'other':x['target']} or a.get('reviewed') is not True:raise RuntimeError('patch mismatch '+x['source'])
 out.append({'translation_id':x['translation_id'],'target':x['target'],'reviewed':True,'status':r.status_code})
(D/'upload-response.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');read=[]
for x in rows:
 r=requests.get(base+'/resource_translations/'+x['translation_id'],headers=H,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];got=a.get('strings') or {};exact=got=={'other':x['target']} and a.get('reviewed') is True
 read.append({'translation_id':x['translation_id'],'source':x['source'],'target':x['target'],'readback':got,'reviewed':a.get('reviewed'),'exact':exact})
 if not exact:raise RuntimeError('readback mismatch '+x['source'])
(D/'api-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');print('Patched and verified all four terminology corrections.')
