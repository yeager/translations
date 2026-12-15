import json,requests
from pathlib import Path
root=Path('translations/Transifex/2026-12-15/authentik')
E={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
H={'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
changes=[
 {'translation_id':'o:authentik:p:authentik:r:backend:s:fff5320a4ed69ba855af41e1be0743c6:l:sv_SE','source':'This email address can\'t be used for MFA. Contact your administrator.','target':'Den här e-postadressen kan inte användas för MFA. Kontakta administratören.'},
 {'translation_id':'o:authentik:p:authentik:r:frontend:s:b3070e474b9c4eb2852c7646d08d29e8:l:sv_SE','source':'Authenticate','target':'Logga in'},
 {'translation_id':'o:authentik:p:authentik:r:frontend:s:9b2804a7658b6214686e6b79d6141990:l:sv_SE','source':'Use your passkey or security key to authenticate.','target':'Använd din passnyckel eller säkerhetsnyckel för att logga in.'},
]
for c in changes:
 url='https://rest.api.transifex.com/resource_translations/'+c['translation_id']
 r=requests.get(url,headers=H,timeout=60);r.raise_for_status();d=r.json()['data'];old=d['attributes'].get('strings')or{}
 if any(old.values()):raise RuntimeError('Translation is no longer empty; refusing overwrite: '+c['translation_id'])
 c['before_forms']=old;c['after_forms']={'other':c['target']};c['status']='pending'
 payload={'data':{'type':'resource_translations','id':c['translation_id'],'attributes':{'strings':c['after_forms']}}}
 r=requests.patch(url,headers=H,json=payload,timeout=60);c['http_status']=r.status_code
 if r.status_code>=400:c['status']='api_error';c['error']=r.text[:700];continue
 r=requests.get(url,headers=H,timeout=60);r.raise_for_status();d=r.json()['data'];c['readback_forms']=d['attributes'].get('strings')or{};c['readback_verified']=(c['readback_forms']==c['after_forms']);c['reviewed_flag']=d['attributes'].get('reviewed');c['status']='updated_and_verified' if c['readback_verified'] else 'readback_mismatch'
(root/'empty-strings-submission.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('submitted',len(changes),'verified',sum(c.get('readback_verified',False) for c in changes),'errors',sum(c['status']=='api_error' for c in changes))
