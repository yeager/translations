import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={401:('Dra för att ändra ljudvolymen.','Korrekt.'),403:('Dra för att ändra positionen på tidslinjen.','Naturligare formulering.'),414:('Sammanfattning','Vanligare svensk UI-term.'),418:('Sammanfattning','Vanligare svensk UI-term.'),421:('Återställ jobbets status','Använder rätt verb för återställning.'),425:('Flytta längst ned','Svensk riktningsform.'),429:('Visa källan i Finder','Gör bestämd form naturlig.'),430:('Visa målet i Finder','Gör bestämd form naturlig.'),433:('Ta bort slutförda jobb','Enhetlig statusform.'),436:('Visa aktivitetsloggen i Finder','Gör bestämd form naturlig.'),440:('Namnlös','Korrekt för titel/förinställning utan namn.'),445:('Uppspelningsprogram kan använda det här namnet i listan för val av ljud och undertexter.','Förtydligar spelare i mediakontext.'),447:('Klar','Korrekt och naturlig knapptext.'),452:('Sammanfattning av filter','Vanligare svensk UI-term.'),453:('Skicka vidare vanliga metadata','Översätter passthru som att skicka vidare.'),454:('Synkronisera start för ljud och bild','Förklarar A/V på svenska.'),455:('Sammanfattning av storlek','Vanligare svensk UI-term.'),457:('Lägger till en särskild MP4-markör som möjliggör uppspelning på äldre femte generationens iPod-enheter från omkring 2006. Andra inställningar kan påverka kompatibiliteten.','Gör den långa beskrivningen naturlig.'),460:('Kopiera metadata från källan till utdatafilen','Förtydligar källa och mål.'),461:('Justerar starttidsstämplarna för alla ljud- och videoströmmar genom att infoga tomma bildrutor eller ta bort bildrutor. Det kan förbättra synkroniseringen mellan ljud och bild i spelare som inte följer redigeringslistor i MP4.','Rättar den missvisande formuleringen om felaktiga uppspelare.'),462:('Optimera för progressiv nedladdning. Efter kodningen ordnas data om och skrivs om så att filen kan spelas upp direkt via nätverket utan att hela filen först hämtas.','Gör förloppet och nyttan tydliga.'),464:('Behållarformat. Video, ljud och andra spår samlas i en fil av den här typen. Formatet påverkar kompatibiliteten.','Naturligare formulering.'),468:('Sammanfattning av spår','Vanligare svensk UI-term.'),471:('Välj vilka titlar som ska läggas till i kön:','Naturligare svensk frågeform.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(400,480):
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
(b/'review-400-479.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-400-479.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
