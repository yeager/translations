import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={486:('Invertera läge','Kortare och tydligare.'),489:('Intervall:','Bättre term för ett kodningsintervall.'),491:('Första sekunden som ska kodas.','Naturligare instruktion.'),493:('Sluttid i sekunder','Korrekt.'),494:('Sista sekunden som ska kodas.','Naturligare instruktion.'),495:('Slutpunkt för klippning','Gör trimfunktionen begriplig.'),496:('Slutkapitel','Kortare etikett.'),497:('Sista kapitlet som ska kodas.','Naturligare instruktion.'),499:('Val av intervall','Naturligare rubrik.'),500:('Val av källintervall. Som standard väljs alla kapitel och hela källan kodas.','Tar bort onödiga kommer att-konstruktioner.'),501:('Sluttid i bildrutor','Korrekt.'),502:('Sista bildrutan som ska kodas.','Naturligare instruktion.'),504:('Startkapitel','Kortare etikett.'),505:('Första kapitlet som ska kodas.','Naturligare instruktion.'),506:('Slutpunkt för klippning','Gör trimfunktionen begriplig.'),507:('Starttid i bildrutor','Korrekt.'),508:('Första bildrutan som ska kodas.','Naturligare instruktion.'),509:('Slutpunkt för klippning','Gör trimfunktionen begriplig.'),512:('Visa källan i Finder','Gör bestämd form naturlig.'),514:('Sammanfattning','Vanligare svensk UI-term.'),523:('Visa alla främst','Korrekt Mac-menynamn på svenska.'),531:('HandBrakes webbplats','Svensk genitivform.'),532:('Diskussionsforum på nätet','Naturlig och tydlig formulering.'),542:('Gå till markeringen','Naturligare UI-term.'),544:('Sök nästa','Enhetlig term för Find.'),545:('Sök föregående','Enhetlig term för Find.'),546:('Använd markeringen i sökningen','Gör sökfunktionen tydlig.'),556:('Stoppa uppläsning','Naturlig tillgänglighetsåtgärd.'),557:('Starta uppläsning','Naturlig tillgänglighetsåtgärd.'),559:('Klistra in och anpassa stilen','Naturligare Mac-menynamn.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(480,560):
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
(b/'review-480-559.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-480-559.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
