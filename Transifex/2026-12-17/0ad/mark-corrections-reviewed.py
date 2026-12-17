import json
from pathlib import Path
import requests
root=Path(__file__).parent
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
items={}
for f in root.glob('line-review-*-readback.json'):
 d=json.loads(f.read_text())
 for x in d.get('changes',[]):items[x['translation_id']]=x
changed=0
for tid,x in items.items():
 u='https://rest.api.transifex.com/resource_translations/'+tid
 g=s.get(u,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes']
 if attrs.get('reviewed') is not True:
  p=s.patch(u,json={'data':{'type':'resource_translations','id':tid,'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();changed+=1
 g=s.get(u,timeout=60);g.raise_for_status();attrs=g.json()['data']['attributes']
 if attrs.get('reviewed') is not True:raise RuntimeError('review flag not verified '+tid)
for f in root.glob('line-review-*-readback.json'):
 d=json.loads(f.read_text())
 for x in d.get('changes',[]):x.update(reviewed_flag=True,reviewed_status_readback_verified=True)
 d['reviewed_status_verified']=len(d.get('changes',[]));f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'corrections':len(items),'reviewed_status_patches_sent':changed,'reviewed_status_verified':len(items)}))
