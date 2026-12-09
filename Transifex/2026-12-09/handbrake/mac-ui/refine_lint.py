import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent
new={12:'Valbeteende…',44:'Valbeteende…',48:'Valbeteende…',278:'Skalad videobredd. Antal bildpunkter i bredd som ska kodas. Beroende på inställningarna för anamorfisk bild och utfyllnad kan bredden skilja sig från visningsbredden',294:'Skalad videohöjd. Antal bildpunkter i höjd som ska kodas. Beroende på inställningarna för anamorfisk bild och utfyllnad kan höjden skilja sig från visningshöjden',311:'Om det här inte är aktiverat begränsas de skalade dimensionerna till källans dimensioner',367:'Om visningsstorleken ändras sträcks videon ut',394:'Aktivera eller inaktivera spår.',923:' Anpassad till skärmen',1005:'HandBrake saknar behörighet att skriva till den här mappen. Klicka på ”Tillåt” för att ge HandBrake skrivbehörighet',1137:' FPS CFR',1138:' FPS PFR',1194:'Standard: '}
reviews=json.loads((b/'review.json').read_text()); by={r['order']:r for r in reviews}; tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
receipts=[]
for n,target in new.items():
 r=by[n];rid=r['id'];url='https://rest.api.transifex.com/resource_translations/'+rid;before=r['target_after'];cur=get(url);value=(cur['attributes'].get('strings') or {}).get('other','')
 if value not in (before,target):raise SystemExit(f'Concurrent edit at {n}')
 status='unchanged'
 if value!=target:
  req=urllib.request.Request(url,data=json.dumps({'data':{'id':rid,'type':'resource_translations','attributes':{'strings':{'other':target}}}},ensure_ascii=False).encode(),headers=h,method='PATCH')
  try:
   with urllib.request.urlopen(req,timeout=45) as f:status=f.status
  except Exception as e:status=getattr(e,'code',None)
 rb=get(url);assert (rb['attributes'].get('strings') or {}).get('other','')==target
 receipts.append({'order':n,'id':rid,'before':before,'after':target,'status':status,'verified':True,'readback':rb})
 r['target_after']=target;r['comment']=(r['comment']+' ' if r['comment'] else '')+'Korrigerat efter linton; format och interpunktion följer källan.'
 # update corresponding per-batch file
 first=(n//80)*80;last=first+79
 if first==1200:last=1280
 fp=b/f'review-{first:03d}-{last:03d}.json';batch=json.loads(fp.read_text());batch[n-first]=r;fp.write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
 # add or replace receipt in batch receipt
 rp=b/f'api-receipt-{first:03d}-{last:03d}.json';batchr=json.loads(rp.read_text());batchr=[x for x in batchr if x['order']!=n];batchr.append(receipts[-1]);batchr.sort(key=lambda x:x['order']);rp.write_text(json.dumps(batchr,ensure_ascii=False,indent=2)+'\n')
(b/'review.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');print('lint refinements read back',len(receipts))
