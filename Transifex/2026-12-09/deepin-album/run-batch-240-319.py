import json, requests, re
from pathlib import Path
D=Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
RES=['o:linuxdeepin:p:deepin-album:r:deepin-album','o:linuxdeepin:p:deepin-album:r:3c67c590e666419e51852a377d333726']
def fetch(rid):
 p={'filter[resource]':rid,'filter[language]':'l:sv','include':'resource_string','limit':1000}
 r=requests.get('https://rest.api.transifex.com/resource_translations',params=p,headers=H,timeout=60);r.raise_for_status(); j=r.json()
 inc={x['id']:x['attributes'] for x in j.get('included',[]) if x['type']=='resource_strings'}
 rows=[]
 for t in j['data']:
  sid=t['relationships']['resource_string']['data']['id']; s=inc[sid]; order=s.get('attributes',{}).get('occurrences')
  # Use stable source/context order from saved complete snapshot.
  rows.append((t,s))
 return rows
snap={}
for rid in RES:
 data=fetch(rid); snap[rid]={t['id']:(t,s) for t,s in data}
# Saved order assignments are the agreed ordering for these duplicated resources.
old=json.load(open(D/'main-current.json'))
base=[x for ix,x in enumerate(old) if 240<=ix<320]
assert len(base)==80
# Confirm both live resource copies still match the saved reviewed source/context and target before editing.
for row in base:
 for rid in RES:
  # translation key maps source id to translation id
  tr_id=row['id'].replace(row['resource'],rid)
  assert tr_id in snap[rid], (rid,tr_id)
  t,s=snap[rid][tr_id]
  sa=s
  assert sa.get('strings',{}).get('other')==row['source'], (row['order'],'source mismatch')
  assert t['attributes'].get('strings',{}).get('other')==row['translation'], (row['order'],'translation mismatch')
fixes={251:'Filerna tas bort permanent efter det antal dagar som visas för dem.',262:'1 bild hittades',263:'%1 bilder hittades',264:'1 video hittades',265:'%1 videor hittades',266:'%1 objekt hittades'}
review=[]
for row in base:
 x=dict(row); x['reviewed']=True; x['review_note']='Radgranskad svenska, betydelse, kontext, terminologi och format.'
 x['reviewed_translation']=fixes.get(row['order'],row['translation']); review.append(x)
# Update only four rows, mirrored in duplicate resources, then read back every reviewed string.
patches=[]
for row in review:
 if row['order'] not in fixes: continue
 for rid in RES:
  tid=row['id'].replace(row['resource'],rid)
  patches.append({'id':tid,'type':'resource_translations','attributes':{'strings':{'other':fixes[row['order']]}}})
for x in patches:
 r=requests.patch('https://rest.api.transifex.com/resource_translations/'+x['id'],headers={**H,'Content-Type':'application/vnd.api+json'},json={'data':x},timeout=120)
 if not r.ok: raise RuntimeError(f'{r.status_code} {r.text[:1000]}')
readback=[]
for row in review:
 for rid in RES:
  tid=row['id'].replace(row['resource'],rid)
  r=requests.get('https://rest.api.transifex.com/resource_translations/'+tid,headers=H,timeout=60);r.raise_for_status(); got=r.json()['data']['attributes']['strings']['other']
  expected=fixes.get(row['order'],row['translation']); assert got==expected,(row['order'],rid,got,expected)
  readback.append({'translation_id':tid,'resource':rid,'order':row['order'],'source':row['source'],'target':got,'verified':True})
changes=[]
for row in review:
 if row['order'] in fixes:
  changes.append({'order':row['order'],'source':row['source'],'before':row['translation'],'after':fixes[row['order']],'reason':{251:'Rewrite the awkward literal timing phrase while retaining that the displayed number of days controls deletion.',262:'Use a natural Swedish result-count construction.',263:'Correct Swedish plural agreement; use passive result wording.',264:'Use natural result-count construction with common gender agreement.',265:'Correct Swedish plural agreement; use passive result wording.',266:'Use consistent passive result wording for count.'}[row['order']]})
(D/'batch-240-319-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'batch-240-319-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n')
(D/'batch-240-319-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'api readback',len(readback),'corrections',len(changes))
