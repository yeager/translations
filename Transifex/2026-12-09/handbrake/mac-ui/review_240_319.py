import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
240:('Finjustering:','Översätter Tune som inställningskategori.'),243:('Skala förhandsvisningen så att den fyller skärmen.','Naturligare instruktion.'),244:('Koda och spela upp en förhandsvisningsvideo med de aktuella inställningarna.','Gör videon till förhandsvisningens objekt.'),245:('Kodningens längd i sekunder.','Klargör vad sekunderna anger.'),247:('Anpassa till skärmen','Naturlig UI-term.'),253:('förhandsvisningsbild','Förtydligar vad bilden föreställer.'),254:('Startpunkt för kodning av förhandsvisningen.','Undviker en kedja av substantiv.'),259:('Beskär nederkant','Använder tydlig svensk riktning.'),260:('Beskärning av nederkanten i bildpunkter','Naturligare formulering.'),271:('Fyll ut upptill','Korrekt åtgärdsform.'),272:('Kantens bredd upptill i bildpunkter','Tydligare hjälptext.'),274:('Beskär nederkant','Använder tydlig svensk riktning.'),278:('Skalad videobredd. Antal bildpunkter i bredd som ska kodas. Beroende på inställningarna för anamorfisk bild och utfyllnad kan bredden skilja sig från visningsbredden.','Gör den tekniska förklaringen idiomatisk.'),280:('Beskär överkant','Använder tydlig svensk riktning.'),281:('Beskärning av överkanten i bildpunkter','Naturligare formulering.'),283:('Färg på kanten som läggs till runt videon','Idiomatisk formulering.'),286:('Beskär högerkant','Använder tydlig svensk riktning.'),290:('Videons maximala lagringshöjd.','Kortare och tydligare.'),294:('Skalad videohöjd. Antal bildpunkter i höjd som ska kodas. Beroende på inställningarna för anamorfisk bild och utfyllnad kan höjden skilja sig från visningshöjden.','Gör den tekniska förklaringen idiomatisk.'),300:('Beskär vänsterkant','Använder tydlig svensk riktning.'),301:('Beskärning av vänsterkanten i bildpunkter','Naturligare formulering.'),302:('Pixelproportionens täljare','Följer etablerad HandBrake-term.'),303:('Pixelproportionen anger bildpunkternas form.\n\nFörhållandet 1:1 ger kvadratiska bildpunkter. Övriga värden ger rektangulära bildpunkter.\nUppspelningsprogram skalar bilden för att uppnå det angivna bildförhållandet.','Rättar stavfel och använder etablerad term.'),305:('Beskär överkant','Använder tydlig svensk riktning.'),308:('Videons maximala lagringsbredd.','Kortare och tydligare.'),311:('Om det här inte är aktiverat begränsas de skalade dimensionerna till källans dimensioner.','Naturligare villkorsmening.'),313:('Pixelproportion:','Följer etablerad HandBrake-term.'),318:('Bredd (svarta fält på sidorna)','Förklarar pillarbox på naturlig svenska.'),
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
for n in range(240,320):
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
(b/'review-240-319.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-240-319.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
