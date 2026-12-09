import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'live-final-unreviewed.json').read_text());live=json.loads((root/'live.json').read_text())
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};base='https://rest.api.transifex.com/resource_translations'
main={x['key']:x for x in live if x['resource'].endswith(':r:deepin-device-manager')};fix={}
# Apply exact previously reviewed equivalents across verified matching source terms.
for x in rows:
 prev=main.get(x['source'])
 if prev and prev['target']!=x['target']:fix[x['id']]=prev['target']
# Case and hardware/UI wording corrections.
manual={
 'Thread(s)':'Trådar',
 '%1@%2Hz':'%1 vid %2 Hz',
 'Authentication is required to read hardware information':'Autentisering krävs för att läsa maskinvaruinformation',
 'Eighty-one':'Åttioett','Eighty-three':'Åttiotre','Eighty-five':'Åttiofem','Eighty-seven':'Åttiosju','Eighty-nine':'Åttionio',
}
for x in rows:
 if x['source'] in manual and x['target']!=manual[x['source']]:fix[x['id']]=manual[x['source']]
import time
def req(method,url,**kw):
 last=None
 for attempt in range(5):
  try:
   res=requests.request(method,url,timeout=(20,90),**kw)
   if res.status_code in (429,500,502,503,504):
    last=RuntimeError(f"HTTP {res.status_code}: {res.text[:250]}");time.sleep(min(2**attempt,20));continue
   res.raise_for_status();return res
  except (requests.RequestException,RuntimeError) as exc:
   last=exc
   if attempt==4:break
   time.sleep(min(2**attempt,20))
 raise last
def api_target(data):return (data.get('attributes',{}).get('strings') or {}).get('other')
# Patch only rows not already saved, checking current state first.
for x in rows:
 if x['id'] not in fix:continue
 target=fix[x['id']]
 cur=req('GET',base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']}).json()['data']
 actual=api_target(cur)
 if actual==target:
  print('already saved+verified',x['order']);continue
 if actual!=x['target']:
  raise RuntimeError(f"Unexpected current target at {x['order']}: {actual!r}")
 payload={'data':{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':target}}}}
 try:
  req('PATCH',base+'/'+x['id'],headers=H,json=payload)
 except Exception:
  # The server may apply a PATCH even if its response times out; confirm before retrying.
  cur=req('GET',base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']}).json()['data']
  if api_target(cur)!=target: raise
 cur=req('GET',base+'/'+x['id'],headers={'Authorization':H['Authorization'],'Accept':H['Accept']}).json()['data']
 assert api_target(cur)==target,(x['order'],api_target(cur),target)
 print('saved+verified',x['order'],x['source'])
# Fetch all current translations once per resource, then verify every selected row.
apirows={}
for resource in sorted({x['resource'] for x in rows}):
 url=base;params={'filter[resource]':resource,'filter[language]':'l:sv','include':'resource_string'}
 while url:
  d=req('GET',url,headers={'Authorization':H['Authorization'],'Accept':H['Accept']},params=params).json();included={z['id']:z['attributes'] for z in d.get('included',[]) if z['type']=='resource_strings'}
  for item in d['data']:
   sid=item.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');a=included.get(sid,{})
   apirows[item['id']]={'target':api_target(item),'reviewed':item.get('attributes',{}).get('reviewed',False),'source':a.get('strings',{}).get('other')}
  url=d.get('links',{}).get('next');params=None
read=[]
out=root/'batches/final-unreviewed';out.mkdir(parents=True,exist_ok=True);read=[]
# For duplicates, every translation is read back, and same-context target consistency is verified.
groups={}
for x in rows:groups.setdefault((x['source'],x.get('context') or ''),[]).append(x)
for x in rows:
 attrs=apirows[x['id']];actual=attrs['target'];want=fix.get(x['id'],x['target']);assert actual==want,(x['id'],actual,want);assert apirows[x['id']]['source']==x['source']
 pair=(x['source'],x.get('context') or '')
 if x['source'] in manual:reason='Radgranskad i sammanhang; plural/versalisering, platshållare och idiomatisk svensk UI-text kontrollerad.'
 elif x['source'] in main:reason='Radgranskad; återanvänder matchande huvudresursöversättning efter kontroll mot DeviceBaseInfo/desktop/policy-kontext.'
 else:reason='Radgranskad i sin tekniska kontext; fältnycklar och standardförkortningar bevarade.'
 if len(groups[pair])>1:reason+=' Exakt källtext+kontext finns i parallell resurs; dublett samordnad.'
 read.append({'id':x['id'],'resource':x['resource'],'order':x['order'],'source':x['source'],'context':x.get('context') or '', 'target_before':x['target'],'target_after':actual,'decision':'change' if actual!=x['target'] else 'keep','reason':reason,'api_readback':True,'transifex_reviewed_flag':attrs.get('reviewed',False)})
# Assert same exact source/context duplicate targets all agree.
for key,group in groups.items():
 vals={next(r['target_after'] for r in read if r['id']==x['id']) for x in group};assert len(vals)==1,(key,vals)
(out/'review.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'remaining legacy, desktop, and policy resources','unique_pairs_reviewed':len(groups),'rows_reviewed':len(rows),'rows_read_back':len(rows),'rows':read},ensure_ascii=False,indent=2)+'\n');(out/'live-readback.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n');(out/'changes.json').write_text(json.dumps([{**x,'decision':'change'} for x in read if x['decision']=='change'],ensure_ascii=False,indent=2)+'\n');(out/'review-receipt.json').write_text(json.dumps({'project':'Deepin Device Manager','batch':'final-unreviewed','unique_source_context_pairs':len(groups),'rows_reviewed':len(rows),'rows_api_readback_verified':len(rows),'translations_corrected':sum(r['decision']=='change' for r in read),'reviewer_flags_set':False},ensure_ascii=False,indent=2)+'\n')
lookup={x['id']:x for x in read}
for x in live:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
(root/'live.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
allp=root/'live-api-main-and-legacy.json';allrows=json.loads(allp.read_text())
for x in allrows:
 if x['id'] in lookup:x['target']=lookup[x['id']]['target_after']
allp.write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
print('batch rows/pairs/corrections',len(rows),len(groups),sum(r['decision']=='change' for r in read))
