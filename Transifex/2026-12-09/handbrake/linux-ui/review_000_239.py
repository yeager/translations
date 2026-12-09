import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent
S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text())
ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
1:('_Öppna källa…','Open Source avser här mediekällan, inte öppen källkod.'),
15:('Lista med _förinställningar','Naturligare svensk ordföljd för menyalternativet.'),
43:('Lägg till _sökning efter främmande språk','Funktionen söker efter undertexter för främmande språk; nuvarande översättning antyder ljudsökning.'),
50:('Rendera undertexten över videon.\n\nUndertexten blir en del av videon och kan inte stängas av.','Stängas av är naturligare svensk UI-text.'),
58:('Källans undertextspår\n\nDu kan välja bland de undertexter som identifieras i källfilen.\n\nDet finns också ett särskilt spåralternativ: ”Sökning efter främmande språk”. Det lägger till ett extra kodningspass som söker efter undertexter som kan höra till scener på främmande språk. Funktionen används bäst tillsammans med alternativet ”Tvingad”.','Korrigerar produktfunktionens namn och gör beskrivningen idiomatisk.'),
67:('Pausa','Knapptexten ska vara verb, inte substantivet paus.'),
71:('När jobbet är klart:','Gör villkoret fullständigt på svenska.'),
72:('Visa/dölj panelen med köinformation','Undviker den svårbegripliga sammansättningen ködetaljpanelen.'),
74:('Markera den valda posten i kön som väntande. Köjobbet återställs till väntande och kan köras igen.','Tydligare och mer idiomatisk instruktion.'),
89:('Paustid:','Kompakt och idiomatisk etikett.'),
99:('Öppna källa','Källan är media som ska bearbetas, inte källkod.'),
130:('Behållarformat för kodade spår.','Förklarar formatets funktion utan det osvenska verbet muxa.'),
133:('Synkronisera ljud och bild vid start','Ersätter blandningen A/V Start med begriplig svensk etikett.'),
134:('Justerar de första tidsstämplarna för alla ljud- och videoströmmar genom att infoga tomma bildrutor eller ta bort bildrutor. Det kan förbättra synkroniseringen av ljud och bild i spelare som inte följer MP4-redigeringslistor.','Hedrar är en felöversättning av honor här; följer återger funktionen korrekt.'),
148:('<b>Orientering och beskärning</b>','Skriver ut svensk konjunktion i gränssnittet.'),
160:('<b>Upplösning och skalning</b>','Skriver ut svensk konjunktion i gränssnittet.'),
168:('Pixelproportion:','Använder etablerad svensk videoterm och förenhetligar med beskrivningen.'),
169:('Pixelproportionen anger pixlarnas form. Ett förhållande på 1:1 ger kvadratiska pixlar. Andra värden ger rektangulära pixlar. Uppspelare skalar bilden så att den får det angivna bildförhållandet.','Förenhetligar terminologin och förbättrar meningsbyggnaden.'),
171:('Pixelproportionen anger pixlarnas form. Ett förhållande på 1:1 ger kvadratiska pixlar. Andra värden ger rektangulära pixlar. Uppspelare skalar bilden så att den får det angivna bildförhållandet.','Förenhetligar terminologin och förbättrar meningsbyggnaden.'),
173:('Detta är bredden som videon lagras med. De faktiska visningsmåtten blir annorlunda om pixelproportionen inte är 1:1.','Använder konsekvent terminologi och kortare svensk formulering.'),
175:('Detta är höjden som videon lagras med. De faktiska visningsmåtten blir annorlunda om pixelproportionen inte är 1:1.','Använder konsekvent terminologi och kortare svensk formulering.'),
179:('Om funktionen inte är aktiverad begränsas de skalade måtten till källans mått.','Rättar den grammatiskt ofullständiga inledningen.'),
183:('Vänsterutfyllnad','Namnger värdet som en inställningsetikett i stället för en uppmaning.'),
184:('Övre utfyllnad','Namnger värdet som en inställningsetikett.'),
185:('Nedre utfyllnad','Namnger värdet som en inställningsetikett.'),
186:('Högerutfyllnad','Namnger värdet som en inställningsetikett i stället för en uppmaning.'),
190:('Om visningsstorleken ändras sträcks videon ut.','Återger följden utan att tilltala användaren som utförare.'),
203:('Avblockeringsfiltret tar bort en vanlig typ av komprimeringsartefakt. Om källan har blockighet kan filtret hjälpa till att minska den.','Ersätter den oidiomatiska sammansättningen blockborttagningsfilter.'),
208:('Brusreduceringsfiltret minskar eller tar bort synligt brus och kornighet. Filmkorn och andra högfrekventa bruskomponenter är svåra att komprimera. När filtret används på sådant material kan filerna bli mindre.','Rättar kongruens och gör beskrivningen mer naturlig.'),
209:('Brusreduceringsfiltret minskar eller tar bort synligt brus och kornighet. Filmkorn och andra högfrekventa bruskomponenter är svåra att komprimera. När filtret används på sådant material kan filerna bli mindre.','Förenhetligar den dubblerade beskrivningen.'),
229:('Aktiverar variabel bildfrekvens med ett högsta värde som bestäms av bildfrekvensinställningen.','Undviker den upprepade och otydliga formuleringen toppgräns/toppbildfrekvens.'),
}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for src in S:
 a=src['attributes'];n=a['appearance_order']
 if n>239:continue
 rid=src['id']+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid
 old=(ts[src['id']]['attributes'].get('strings') or {}).get('other','');new,comment=M.get(n,(old,''));verified=(old==new);status='unchanged'
 if old!=new:
  cur=get(url);curstr=(cur['attributes'].get('strings') or {}).get('other','')
  if curstr!=old and curstr!=new:raise SystemExit(f'Concurrent translation change at order {n}')
  if curstr!=new:
   payload={'data':{'id':rid,'type':'resource_translations','attributes':{'strings':{'other':new}}}}
   req=urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),headers=h,method='PATCH')
   try:
    with urllib.request.urlopen(req,timeout=45) as f:status=f.status
   except Exception as e:status=getattr(e,'code',None)
  rb=get(url);verified=(rb['attributes'].get('strings') or {}).get('other','')==new
  receipts.append({'order':n,'id':rid,'before':old,'after':new,'status':status,'verified':verified,'readback':rb})
 reviews.append({'order':n,'id':rid,'source':a.get('strings',{}).get('other',''),'target_before':old,'target_after':new,'comment':comment,'manual_reviewed':True,'transifex_review_flag_unchanged':True})
if len(reviews)!=240:raise SystemExit(f'Expected 240 rows, got {len(reviews)}')
(b/'review-000-239.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-000-239.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(reviews),'changed',len(receipts),'readback_verified',sum(x['verified'] for x in receipts))
