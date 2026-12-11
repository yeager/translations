import gzip, json, time
from pathlib import Path
import requests
ROOT=Path(__file__).parent
rows=json.load(gzip.open(ROOT/'planetary-features-unreviewed-live-current.json.gz','rt',encoding='utf-8'))
ordered=[
'Junina Catenae','Samhain Catenae','Baltay Catena','Pongal Catena','Uhola Catenae','Makahiki Labyrinthus','Ahuna Mons','Liberalia Mons','Yamor Mons','Vendimia Planitia','Hanami Planum','Japanese cherry blossom festival.','Homowo Regio','Ga people (Ghana) harvest festival to celebrate all local crops. Celebrations begin in May and culminate in August.','Niman Rupes','Nar Sulcus','Lughnasa Tholus','Celtic harvest festival, traditionally celebrated on August 1.','Dalien Tholus','Wangala Tholus','Cosecha Tholus','Colombian harvest festival, Fiestas de La Cosecha, held in August at Pereira. (Cosecha means ‘harvest’ in Spanish).','Kwanzaa Tholus','African-American festival (”First Fruits”) based on ancient African harvest festivals (from December 26 to January 1).','Aymuray Tholi','Hosil Tholus','Hosil bayrami; Uzbek (Central Asia) cotton harvest festival.','Mikeli Tholus','Bagach Tholus','Belarusian harvest festival (21 September).','Lohri Tholus','Punjabi (Pakistan, NW India) harvest festival. Held on January 13.','Kekri Tholus','Cerealia Tholus']
overrides={
'Homowo Regio':'Homowo Regio',
'Ga people (Ghana) harvest festival to celebrate all local crops. Celebrations begin in May and culminate in August.':'Ga-folkets skördefestival i Ghana firar alla lokala grödor. Firandet inleds i maj och kulminerar i augusti.',
'Colombian harvest festival, Fiestas de La Cosecha, held in August at Pereira. (Cosecha means ‘harvest’ in Spanish).':'Colombiansk skördefestival i Pereira i augusti: Fiestas de la Cosecha (cosecha betyder ”skörd” på spanska).',
'African-American festival (”First Fruits”) based on ancient African harvest festivals (from December 26 to January 1).':'Afroamerikansk festival (”de första frukterna”) med rötter i forntida afrikanska skördefester. Den firas 26 december–1 januari.',
'Hosil bayrami; Uzbek (Central Asia) cotton harvest festival.':'Hosil bayrami; uzbekisk bomullsskördefestival i Centralasien.',
'Punjabi (Pakistan, NW India) harvest festival. Held on January 13.':'Skördefest i Punjab (Pakistan och nordvästra Indien) den 13 januari.'}
by={r['source']:r for r in rows}
assert len(ordered)==34 and all(s in by for s in ordered)
items=[]
for src in ordered:
 r=by[src];items.append({'translation_id':r['id'],'resource':'stellarium-planetary-features (master)','source':src,'context':r.get('context',''),'original_target':r['target'],'target':overrides.get(src,r['target']),'reviewed':True,'browser_verified':False})
(ROOT/'planetary-features-api-review-batch-024.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
token=next(x.split('=',1)[1].strip().strip('"\'') for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
base='https://rest.api.transifex.com';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};session=requests.Session()
def get(tid):
 for n in range(7):
  res=session.get(base+'/resource_translations/'+tid,headers=headers,timeout=60)
  if res.status_code==429 or res.status_code>=500:time.sleep(min(2**n,30));continue
  res.raise_for_status();return res.json()['data']['attributes']
 raise RuntimeError('API read retries exhausted')
for x in items:
 a=get(x['translation_id']); current=a.get('strings',{}).get('other')
 if a.get('reviewed') is not False or current!=x['original_target']:
  raise RuntimeError('Preflight conflict: '+x['source'])
print('API preflight:',len(items),'rows are unchanged and unreviewed')
for x in items:
 body={'data':{'id':x['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']},'reviewed':True}}}
 for n in range(7):
  res=session.patch(base+'/resource_translations/'+x['translation_id'],headers={**headers,'Content-Type':'application/vnd.api+json'},json=body,timeout=60)
  if res.status_code==429 or res.status_code>=500:time.sleep(min(2**n,30));continue
  res.raise_for_status();break
 else:raise RuntimeError('API update retries exhausted: '+x['source'])
readback=[]
for x in items:
 a=get(x['translation_id']); actual=a.get('strings',{}).get('other')
 if actual!=x['target'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch: '+x['source'])
 readback.append({'translation_id':x['translation_id'],'source':x['source'],'target':actual,'reviewed':True})
(ROOT/'planetary-features-api-review-batch-024-readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('API readback verified:',len(readback),'reviewed rows')
