import json
from pathlib import Path
import requests
D=Path(__file__).parent; rows=json.loads((D/'live-rows.json').read_text())
fixes={
'o:django:p:django:r:contrib-auth:s:5b2137c8b0141c0e5ddef25163a0fad5:l:sv':({'other':'Fyll i ett giltigt användarnamn. Det får endast innehålla icke-accentsatta små och stora bokstäver a-z, A-Z, siffror samt tecknen @/./+/-/_.'},{'other':'Ange ett giltigt användarnamn. Det får bara innehålla bokstäver utan diakritiska tecken (a–z, A–Z), siffror samt tecknen @/./+/-/_.'}),
'o:django:p:django:r:contrib-gis:s:7abf4c1501e4af936f365b6d8614962c:l:sv':({'other':'Ett fel uppstod under transformering till SRID:t hos formulärsfältet.'},{'other':'Ett fel uppstod när geometrin transformerades till det geometriska formulärfältets SRID.'}),
}
by={r['translation_id']:r for r in rows}
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations';groups={}
for tid,(old,new) in fixes.items():
 if by[tid]['target_forms']!=old:raise SystemExit('Local baseline mismatch '+tid)
 r=s.get(base+'/'+tid,timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes']
 if attrs.get('reviewed') or (attrs.get('strings') or {})!=old:raise SystemExit('Live state changed or reviewer-protected '+tid)
 groups.setdefault(tid.split(':s:',1)[0],[]).append({'id':tid,'type':'resource_translations','attributes':{'strings':new}})
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
for resource,data in groups.items():
 r=s.patch(base,json={'data':data},timeout=120);r.raise_for_status()
s.headers.pop('Content-Type',None)
receipt=[]
for tid,(old,new) in fixes.items():
 r=s.get(base+'/'+tid,timeout=60);r.raise_for_status();actual=r.json()['data']['attributes'].get('strings') or {}
 if actual!=new:raise SystemExit('Readback mismatch '+tid)
 receipt.append({'translation_id':tid,'before':old,'after':actual,'readback_verified':True});by[tid]['target_forms']=actual
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-fixes-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
