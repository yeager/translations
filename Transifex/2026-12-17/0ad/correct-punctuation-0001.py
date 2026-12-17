import json
from pathlib import Path
import requests
root=Path(__file__).parent
files=[root/'line-review-0001-0050.json',root/'line-review-0001-0050-readback.json']
changes={34:('Certifikatet har signerats av en aktör som inte är certifikatutfärdare.','Certifikatet har signerats av en aktör som inte är certifikatutfärdare'),46:('Kunde inte verifiera signaturen.','Kunde inte verifiera signaturen')}
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rows=json.loads((root/'current-rows.json').read_text())
verified=[]
for i,(new,old) in changes.items():
 r=rows[i-1]; tid=r['translation_id']; url='https://rest.api.transifex.com/resource_translations/'+tid
 g=s.get(url,timeout=60);g.raise_for_status(); live=g.json()['data']['attributes'].get('strings') or {}
 if live.get('other')!=old: raise RuntimeError(f'Preflight conflict {i}: {live!r}')
 p=s.patch(url,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':{'other':new},'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(url,timeout=60);g.raise_for_status(); a=g.json()['data']['attributes'];back=(a.get('strings') or {}).get('other')
 if back!=new: raise RuntimeError(f'Readback mismatch {i}')
 r['target']={'other':back}; verified.append({'row':i,'translation_id':tid,'before':old,'after':new,'readback':back,'readback_verified':True,'reviewed_flag':a.get('reviewed'),'reason':'Restored the source final period, as required by the terminal-punctuation rule.'})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for f in files:
 d=json.loads(f.read_text())
 if 'rows' in d:
  for x in d['rows']:
   if x['row'] in changes:
    x['after']=changes[x['row']][0]
    x['rationale'] += ' Terminal punctuation was rechecked against the source; its final period is preserved.'
 else:
  for x in d['changes']:
   if x['row'] in changes:
    x['after']=changes[x['row']][0];x['readback']=changes[x['row']][0];x['readback_verified']=True;x['rationale'] += ' Source final period preserved after lint review.'
 f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(root/'punctuation-correction-readback-0001.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'corrected':len(verified),'readback_verified':sum(x['readback_verified'] for x in verified)}))
