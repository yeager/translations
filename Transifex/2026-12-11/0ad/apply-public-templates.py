import json,time,requests
from pathlib import Path
D=Path(__file__).parent;BASE='https://rest.api.transifex.com/resource_translations'
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'};BH={**H,'Content-Type':'application/vnd.api+json;profile="bulk"'}
items=json.loads((D/'public-templates-proposal.json').read_text());rows=json.loads((D/'public-templates-other.json').read_text());assert len(items)==48
byid={r['translation_id']:r for r in rows}
def req(url,method='get',jsondata=None):
 for n in range(6):
  try:
   x=requests.request(method,url,headers=BH if method=='patch' else H,json=jsondata,timeout=60)
   if x.status_code in {429,500,502,503,504}:raise requests.HTTPError(str(x.status_code),response=x)
   x.raise_for_status();return x
  except requests.RequestException:
   if n==5:raise
   time.sleep(min(2**n,20))
for x in items:
 d=req(BASE+'/'+x['translation_id']).json()['data'];a=d['attributes'];assert not any((a.get('strings') or {}).values()) and not a.get('reviewed');assert d['relationships']['resource_string']['data']['id']==byid[x['translation_id']]['source_id']
# One resource, bulk updates also set reviewed. The membership snapshot confirms reviewer role.
body={'data':[{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':x['target_forms'],'reviewed':True}} for x in items]}
r=req(BASE,method='patch',jsondata=body);print('patch',r.status_code)
receipt=[]
for x in items:
 d=req(BASE+'/'+x['translation_id']).json()['data'];a=d['attributes'];assert a.get('strings')==x['target_forms'],(x['translation_id'],a.get('strings'),x['target_forms']);assert a.get('reviewed') is True,(x['translation_id'],a.get('reviewed'));receipt.append({'translation_id':x['translation_id'],'resource_id':x['resource_id'],'resource':x['resource'],'key':x['key'],'source_forms':x['source_forms'],'target_forms':a['strings'],'reviewed':a['reviewed']})
for r in rows:
 x=next((x for x in items if x['translation_id']==r['translation_id']),None)
 if x:r['target_forms']=x['target_forms'];r['translated']=True;r['reviewed']=True
(D/'public-templates-other.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'public-templates-readback.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'updated':len(receipt),'reviewed':sum(x['reviewed'] for x in receipt),'readback_exact':True},ensure_ascii=False))
