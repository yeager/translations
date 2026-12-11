import json
from pathlib import Path
import requests
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
fixes={
'o:django:p:django:r:core:s:b1127a52410582722afbc9b93ca8ae3b:l:sv':({'other':'Galisiska'},{'other':'Galiciska'}),
'o:django:p:django:r:core:s:1ab9dc41f2abf9bbdb7666d8fb36e955:l:sv':({'other':'Brasiliensk portugisiska'},{'other':'Brasiliansk portugisiska'}),
}
by={r['translation_id']:r for r in rows}
env=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations'
for tid,(old,new) in fixes.items():
 if by[tid]['target_forms']!=old: raise SystemExit('Local baseline mismatch: '+tid)
 r=s.get(base+'/'+tid,timeout=60); r.raise_for_status(); attrs=r.json()['data']['attributes']
 if attrs.get('reviewed') or (attrs.get('strings') or {})!=old: raise SystemExit('Live state changed or reviewer-protected: '+tid)
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
payload=[{'id':tid,'type':'resource_translations','attributes':{'strings':new}} for tid,(old,new) in fixes.items()]
r=s.patch(base,json={'data':payload},timeout=120); r.raise_for_status()
s.headers.pop('Content-Type',None)
receipt=[]
for tid,(old,new) in fixes.items():
 r=s.get(base+'/'+tid,timeout=60); r.raise_for_status(); actual=r.json()['data']['attributes'].get('strings') or {}
 if actual!=new: raise SystemExit('Readback mismatch: '+tid)
 by[tid]['target_forms']=actual
 receipt.append({'translation_id':tid,'before':old,'after':actual,'readback_verified':True})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'language-name-fixes-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
