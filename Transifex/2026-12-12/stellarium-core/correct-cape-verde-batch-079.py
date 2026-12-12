import json
from pathlib import Path
import requests
D=Path(__file__).parent
p=D/'planetary-features-batch-079-candidates.json'; rows=json.loads(p.read_text())
x=next(r for r in rows if r['source']=='Town in Cape Verde.')
assert x['target_forms']=={'other':'Town i Kap Verde.'}
assert x['reviewed_target_forms']=={'other':'Town i Kap Verde.'}
new={'other':'Stad i Kap Verde.'}
token=next(line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com'; h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}; s=requests.Session()
r=s.get(base+'/resource_translations/'+x['id'],headers=h,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
assert a.get('reviewed') is True and a.get('strings')==x['reviewed_target_forms']
r=s.patch(base+'/resource_translations/'+x['id'],headers=h,json={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':new,'reviewed':True}}},timeout=60);r.raise_for_status()
r=s.get(base+'/resource_translations/'+x['id'],headers=h,timeout=60);r.raise_for_status();a=r.json()['data']['attributes']
assert a.get('reviewed') is True and a.get('strings')==new
x['reviewed_target_forms']=new;x['reviewed_target']=new['other'];x['reviewer_note']='Granskad rad för rad; rättade det oöversatta engelska ordet Town till Stad.'
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rp=D/'planetary-features-batch-079-api-readback.json';reads=json.loads(rp.read_text());e=next(r for r in reads if r['translation_id']==x['id']);e.update(target_forms=new,reviewed=True,exact=True);rp.write_text(json.dumps(reads,ensure_ascii=False,indent=2)+'\n')
print('Corrected Cape Verde target and verified exact API readback.')
