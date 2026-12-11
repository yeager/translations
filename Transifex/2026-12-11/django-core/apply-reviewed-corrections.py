import json
from pathlib import Path
import requests

D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
# Review decisions are tied to the exact live string IDs and expected current text.
fixes={
'o:django:p:django:r:contrib-admin-js:s:40b79e128c586778053bb87705a8604c:l:sv':({'other':'Föregående (%(months)s %(years)s)'},{'other':'Föregående (%(month)s %(year)s)'},'Corrected altered placeholder names.'),
'o:django:p:django:r:contrib-admin-js:s:007eb7a865e11de7f66429f75681a77f:l:sv':({'other':'Nästa (%(months)s %(years)s)'},{'other':'Nästa (%(month)s %(year)s)'},'Corrected altered placeholder names.'),
'o:django:p:django:r:core:s:e37a518b2e9882038bfb5afa55b7f08d:l:sv':({'other':'Hittade ingen 1%s som matchar frågan.'},{'other':'Ingen %s matchar den angivna sökningen.'},'Removed stray digit and restored the model-name placeholder.'),
'o:django:p:django:r:contrib-postgres:s:dda339cbd9f3a870b45da47a58d68a2f:l:sv':({'other':'Några okända okända nycklar skickades: %(keys)s'},{'other':'Några okända nycklar skickades: %(keys)s'},'Removed duplicated word.'),
'o:django:p:django:r:contrib-humanize:s:af0033caf664657b824d4c15855025f8:l:sv':({'one':'%(value)s triljon','other':'%(value)s biljoner'},{'one':'%(value)s biljon','other':'%(value)s biljoner'},'Corrected English short-scale trillion to Swedish biljon.'),
'o:django:p:django:r:contrib-humanize:s:6f10bc56e69e1281b10aed33a8cee8c0:l:sv':({'one':'%(value)s kvintiljon','other':'%(value)s triljoner'},{'one':'%(value)s triljon','other':'%(value)s triljoner'},'Corrected English short-scale quintillion to Swedish triljon.'),
'o:django:p:django:r:contrib-admin-js:s:d405703de9e5bbabba7584c91dd8452b:l:sv':({'other':'6 p.m.'},{'other':'18:00'},'Localized time in 24-hour Swedish notation.'),
'o:django:p:django:r:contrib-admin-js:s:cbd25d76afa44d5bd4ede09f3d334b6b:l:sv':({'other':'Du har markerat en operation, men du har inte sparat sparat dina ändringar till enskilda fält ännu. Var vänlig klicka OK för att spara. Du kommer att behöva köra operationen på nytt.'},{'other':'Du har valt en åtgärd, men du har ännu inte sparat ändringarna i de enskilda fälten. Klicka på OK för att spara. Du måste sedan köra åtgärden igen.'},'Removed duplicated word and improved naturalness and terminology.'),
'o:django:p:django:r:contrib-admin:s:16254837ac73d49fd5a407a2bdcd50cb:l:sv':({'one':'...och ytterligare %(count)d objekt','other':'...och ytterligare %(count)d objekt'},{'one':'…och ytterligare %(count)d objekt.','other':'…och ytterligare %(count)d objekt.'},'Used Swedish ellipsis and restored sentence-ending punctuation; Swedish objekt has identical singular and plural forms.'),
}
byid={r['translation_id']:r for r in rows}
for tid,(before,after,reason) in fixes.items():
 if tid not in byid: raise SystemExit('Unknown translation ID: '+tid)
 row=byid[tid]
 cur=row['target_forms']
 if cur!=before: raise SystemExit(f'Local baseline mismatch for {tid}: {cur!r}')
 if any(x in (after.values() if isinstance(after,dict) else [after]) for x in ['']): raise SystemExit('Empty target forbidden')
env=Path.home()/'.config/l10n/transifex.env'
token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations'
# Exact-target preflight avoids overwriting concurrent edits.
for tid,(before,after,reason) in fixes.items():
 resp=s.get(base+'/'+tid,timeout=60); resp.raise_for_status()
 attrs=resp.json()['data']['attributes']; curr=attrs.get('strings') or {}
 if curr!=before: raise SystemExit(f'API preflight mismatch for {tid}: {curr!r}')
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"'
groups={}
for tid,(_,after,_) in fixes.items():
 resource=tid.split(':s:',1)[0]
 groups.setdefault(resource,[]).append({'id':tid,'type':'resource_translations','attributes':{'strings':after if isinstance(after,dict) else {'other':after}}})
for resource,items in groups.items():
 resp=s.patch(base,json={'data':items},timeout=120)
 if not resp.ok: print('PATCH response:',resp.status_code,resp.text); resp.raise_for_status()
s.headers.pop('Content-Type',None)
receipt=[]
for tid,(before,after,reason) in fixes.items():
 resp=s.get(base+'/'+tid,timeout=60);resp.raise_for_status(); actual=resp.json()['data']['attributes'].get('strings') or {}
 expected=after if isinstance(after,dict) else {'other':after}
 if actual!=expected: raise SystemExit(f'Readback mismatch for {tid}: {actual!r}')
 row=byid[tid];row['target_forms']=actual
 receipt.append({'translation_id':tid,'before':before,'after':actual,'reason':reason,'readback_verified':True})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'correction-receipt.json').write_text(json.dumps({'project':'o:django:p:django','language':'l:sv','corrections':receipt},ensure_ascii=False,indent=2)+'\n')
print('API readback verified:',len(receipt))
