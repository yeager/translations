import json,time
from pathlib import Path
import requests
D=Path(__file__).parent
TOKEN=next(s.split('=',1)[1].strip() for s in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if s.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
S=requests.Session()
def get(i):
 r=S.get('https://rest.api.transifex.com/resource_translations/'+i,headers=H,timeout=60);r.raise_for_status();return r.json()['data']['attributes']
items=json.load(open(D/'batch-001-proposal.json'));receipt=[]
for j,x in enumerate(items,1):
 a=get(x['id']);old=(a.get('strings')or{}).get('other')
 if old==x['target']:
  receipt.append({'id':x['id'],'target':old,'state':'already-target'});continue
 if old!=x['old']:raise RuntimeError('conflict for '+x['id'])
 body={'data':{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}}}
 r=S.patch('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=H,json=body,timeout=60);r.raise_for_status()
 a=get(x['id']);value=(a.get('strings')or{}).get('other')
 if value!=x['target']:raise RuntimeError('readback mismatch for '+x['id'])
 receipt.append({'id':x['id'],'target':value,'state':'updated'})
 if j%10==0:print('verified',j,'/',len(items),flush=True)
(D/'batch-001-readback.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('saved',sum(x['state']=='updated' for x in receipt),'verified',len(receipt))
