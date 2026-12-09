import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={565:('Dokumentation online','Naturligare svensk term.'),568:('Välj standard','Korrekt åtgärdsform.'),569:('Lägg till i kön','Bestämd form i gränssnittet.'),579:('Lägg till titlar i kön…','Bestämd form och typografisk ellips.'),597:('Lägg till alla titlar i kön','Korrekt.'),598:('Mått','Naturlig svensk term.'),603:('Anpassa till skärmen','Naturlig UI-term.'),607:('Titel att söka igenom.','Korrekt betydelse av scan.'),608:('Sök rekursivt igenom varje undermapp och öppna dess innehåll.','Naturligare och tydligare formulering.'),615:('Titel eller videoklipp som ska kodas. Som standard väljs den längsta titeln.\n\nBlu-ray- och dvd-källor innehåller ofta flera titlar. Den längsta är vanligtvis huvudfilmen.','Bevarar styckeindelningen och använder en naturlig formulering.'),617:('Första kapitlet som ska kodas.','Naturligare instruktion.'),619:('Sista kapitlet som ska kodas.','Naturligare instruktion.'),621:('Längden på det valda källintervallet i formatet timmar:minuter:sekunder.','Gör tidsformatet tydligt.'),623:('Filnamn på den nya videon.','Kortare och tydligare.'),624:('Välj målsökväg','Tydlig knapptext.'),625:('Bläddra för att välja en ny målsökväg för kodningen.','Naturligare formulering.'),635:('Videovinkel som ska kodas. Gäller bara DVD- och Blu-ray-skivor med flera vinklar.','Förtydligar medierna och gör meningen idiomatisk.'),639:('Första sekunden som ska kodas.','Naturligare instruktion.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(560,640):
 src=S[n];a=src['attributes'];sid=src['id'];rid=sid+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid;old=(ts[sid]['attributes'].get('strings') or {}).get('other','');new,comment=M.get(n,(old,''))
 if old!=new:
  cur=get(url);curstr=(cur['attributes'].get('strings') or {}).get('other','')
  if curstr not in (old,new):raise SystemExit(f'Concurrent translation change at {n}')
  status='unchanged'
  if curstr!=new:
   req=urllib.request.Request(url,data=json.dumps({'data':{'id':rid,'type':'resource_translations','attributes':{'strings':{'other':new}}}},ensure_ascii=False).encode(),headers=h,method='PATCH')
   try:
    with urllib.request.urlopen(req,timeout=45) as f:status=f.status
   except Exception as e:status=getattr(e,'code',None)
  rb=get(url);verified=(rb['attributes'].get('strings') or {}).get('other','')==new
  receipts.append({'order':n,'id':rid,'before':old,'after':new,'status':status,'verified':verified,'readback':rb})
 reviews.append({'order':n,'id':rid,'source':a.get('strings',{}).get('other',''),'target_before':old,'target_after':new,'comment':comment,'manual_reviewed':True,'transifex_review_flag_unchanged':True})
if len(reviews)!=80:raise SystemExit(f'Expected 80 rows, got {len(reviews)}')
if any(not r['verified'] for r in receipts):raise SystemExit('API readback verification failed')
(b/'review-560-639.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-560-639.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
