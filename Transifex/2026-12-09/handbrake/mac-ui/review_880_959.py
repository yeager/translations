import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={881:('Inbränning:','Kortare och tydligare.'),882:('Lägg till textning för hörselskadade när sådan finns','Använder etablerad term.'),887:('Bildfrekvens (bildrutor per sekund). Antal bildrutor som visas varje sekund.','Korrigerar upprepningen av bilder/video.'),888:('Genomsnittlig bithastighet varierar kvaliteten så att bithastigheten förblir relativt jämn genom hela videon.','Använder konsekvent svensk teknisk term.'),893:('Samma som källan','Bestämd form.'),897:('Färgområde. Anger värdena för referenssvart och referensvitt. Välj Begränsat för bästa kompatibilitet.','Naturligare instruktion.'),900:('Genomsnittlig bithastighet (kbit/s):','Svensk enhetsförkortning.'),902:('Kodning med flera pass analyserar hela källvideon före kodningen. Informationen gör att kodaren kan välja kvalitet och bithastighet mer träffsäkert i läget Genomsnittlig bithastighet.','Förenklar och förtydligar meningen.'),905:('Finjustering för videokodaren. Justerar kodarförinställningen ytterligare för att passa särskilda användningsområden.','Använder naturlig term för tune.'),908:('Finjustering:','Översätter Tune som inställningskategori.'),912:('Ett snabbare första pass kortar analyspasset vid kodning med flera pass, med något lägre analysnoggrannhet.','Förklarar turboeffekten naturligt.'),915:('Ytterligare alternativ för videokodaren. Endast för avancerad användning.\n\nSyntax: option-1=foo:opt2=bar,baz','Korrekt och bevarar styckeindelningen.'),917:('Snabb avkodning använder inställningar som minskar processoranvändningen när den kodade videon spelas upp. Det kan hjälpa enheter som annars har svårt att spela upp video utan hack.','Byter CPU och gör meningen idiomatisk.'),919:('Videokodare. Avgör videotypen och vilka inställningar som används vid kodning.','Korrekt.'),925:('%lu väntande kodning','Naturlig statusfras.'),926:('%lu väntande kodningar','Naturlig statusfras.'),940:('En fil finns redan på den valda målsökvägen.','Naturligare formulering.'),944:('Lägg till alla titlar i kön','Bestämd form.'),945:('Lägg till jobb i kön','Bestämd form.'),946:('Lägg till jobb i kön','Bestämd form.'),948:('Lägg till titlar i kön','Bestämd form.'),949:('Lägg till titlar i kön…','Bestämd form och typografisk ellips.'),950:('Lägg till i kön','Bestämd form.'),958:('Försök söka igenom ändå','Korrekt betydelse av scan.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(880,960):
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
(b/'review-880-959.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-880-959.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
