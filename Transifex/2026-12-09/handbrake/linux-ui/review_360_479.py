import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
364:('Lägg till en ljudkodare.\nVarje valt källspår kodas med alla valda kodare.','Kortare och naturligare meningsbyggnad.'),
366:('Endast det primära ljudspåret kodas med hela kodarlistan.\nAlla andra sekundära ljudspår kodas endast med den första kodaren.','Rättar den oidiomatiska kommandeformen och artikeln.'),
370:('Markera alla titlar som ska läggas till i kön','Återställer den utelämnade betydelsen i all.'),
373:('Invertera markeringen','Naturlig svensk UI-text.'),
374:('Målfilerna är godkända. Inga dubbletter hittades.','Naturligare svenska än OK och identifierade.'),
377:('Använd automatisk namngivning (utgår från det ändrade källnamnet)','Rättar pluralformen källnamn.'),
378:('Skapa målnamnet utifrån källfilens namn eller volymetiketten','Naturligare svensk meningsbyggnad.'),
381:('Använd filtillägget .m4v för MP4-filer som ska vara kompatibla med iPod och iTunes','Förklarar vad iPod/iTunes-vänligt innebär.'),
384:('Maximal varaktighet för DVD-/Blu-ray-titel (sekunder)','Skriver ut förkortningen.'),
387:('När det här alternativet är markerat används samma inställningar\nför alla titlar när en grupp titlar läggs till i kön.\n\nAvmarkera om du vill kunna ändra inställningarna för varje titel separat.','Rättar kommateringen och gör instruktionen idiomatisk.'),
388:('Visa förhandsgranskningsbild på fliken Sammanfattning','Rättar den oidiomatiska sammanfattningsflik.'),
397:('Som standard ligger slutförda jobb kvar i kön och markeras som slutförda.\nMarkera det här om du vill att de automatiskt ska tas bort från kön.','Förenklar och rättar kön ska rensa sig själv.'),
398:('Energisparläge','Konsekvent med inställningarna under rubriken.'),
400:('Om alternativet är markerat pausas kodningen när enheten\nväxlar till energisparläge. Kodningen återupptas när\nenergisparläget stängs av.','Rättar terminologi och använder en tydlig svensk verbfras.'),
402:('Om alternativet är markerat pausas kodningen när laddaren\nkopplas bort. Kodningen återupptas när enheten ansluts till\nelnätet.','Rättar mains power source till elnätet.'),
404:('Om alternativet är markerat pausas kodningen\nnär batterinivån är låg. Kodningen återupptas när\nbatteriet har laddats.','Naturligare svensk formulering.'),
405:('När kodningen är klar','Gör klart tydligt vad som avslutas.'),
408:('Visa avisering när varje jobb är slutfört','Använder samma term som övriga kötexter.'),
413:('Ange en egen mapp för HandBrakes temporära filer','Använder ett mer lättbegripligt ord än katalog.'),
414:('De temporära filer som HandBrake skapar placeras i den här mappen.\n\nOm du ändrar den här inställningen måste du starta om HandBrake.\n\nInställningen åsidosätter miljövariabeln TEMP, som annars anger mappen.\n\nFlatpak-användare kan behöva ange en mapp för vissa arbetsflöden. Standardstorleken på TEMP-mappen i en Flatpak-sandlåda är hälften av det fysiska minnet, vilket kan vara för lite för exempelvis statistikfilen vid kodning i två pass.','Rättar den felaktiga storleksbeskrivningen och gör instruktionen naturlig.'),
415:('Mapp för temporära filer','Förtydligar vad Temp Directory avser.'),
416:('Stegstorlek för konstant kvalitet','Återger att inställningen anger kvalitetsskjutreglagets stegstorlek.'),
417:('Använd dvdnav i stället för libdvdread','Skriver isär i stället enligt svensk stavning.'),
421:('Skala ned HD-förhandsvisningar','Svensk stavning och konsekvent gränssnittsterm.'),
436:('Välj vilka bildrutor som ska förhandsgranskas.','Tydligare svensk instruktion.'),
439:('Förhandsgranskningens kodningsförlopp','Rubrik, inte uppmaning.'),
440:('Klicka för att växla till eller från helskärmsläge','Tar bort en punkt som saknas i källan och förtydligar växlingen.'),
441:('Ange längden på förhandsvisningen i sekunder.','Rättar den onödiga komman.'),
449:('Lista över inbäddade undertexter','Naturligare svensk ordföljd.'),
452:('Lista över undertextspår som finns i källan.','Tar bort felaktigt komma och förtydligar källan.'),
454:('Ange namnet på undertextspåret.\n\nSpelare kan visa namnet i listan där undertexter väljs.','Förtydligar användningen av spårnamnet.'),
456:('Teckenkod','Följer etablerad term i swedish-foss-terminology.'),
459:('Ange undertextens språk.\nSpelare använder värdet i undertextmenyerna.','Rättar oidiomatisk meningsbyggnad och komma.'),
460:('Ange teckenkoden för SRT-filen du importerar.\n\nSRT-filer kan använda många olika teckenkoder.\nVi konverterar teckenkoden till UTF-8.\nKällans teckenkod behövs för att kunna göra konverteringen.','Följer etablerad terminologi och rättar kommateringen.'),
461:('Välj den SRT-fil som ska importeras.','Naturligare svensk instruktion.'),
463:('Justera förskjutningen mellan videons och SRT-filens tidsstämplar i millisekunder','Rättar felaktig kommatering.'),
466:('Rendera undertexten över videon.\nUndertexten blir en del av videon och kan inte stängas av.','Förenhetligar saköversättningen med rad 50 och bevarar källans radbrytning.'),
469:('Lista över ljudspår som finns i källan.','Tar bort felaktigt komma och förtydligar källan.'),
470:('Ange namnet på ljudspåret.\n\nSpelare kan visa namnet i listan där ljudspår väljs.','Förtydligar användningen av spårnamnet.'),
473:('<b>Dynamisk omfångskompression:</b> Justera ljudspårets dynamiska omfång i utdatafilen.\n\nFör källjud med stort dynamiskt omfång, alltså med mycket starka och mycket svaga ljud,\nkan DRC minska omfånget genom att dämpa starka ljud och förstärka svaga ljud.','Rättar grammatik, återger compression med etablerad svensk term och bevarar styckena.'),
474:('Välj ljudkodek för att koda spåret.','Rättar den oidiomatiska konstruktionen kodek att koda med.'),
478:('Ange bithastigheten som ska användas när spåret kodas.','Rättar den oidiomatiska konstruktionen.'),
479:('<b>Kvalitet:</b> Justera utdatafilens kvalitet om kodeken stöder det.','Rättar pluralformen och den felplacerade komman.'),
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
 if not 360<=n<480:continue
 sid=src['id'];rid=sid+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid;old=(ts[sid]['attributes'].get('strings') or {}).get('other','');new,comment=M.get(n,(old,''));verified=(old==new);status='unchanged'
 if old!=new:
  cur=get(url);curstr=(cur['attributes'].get('strings') or {}).get('other','')
  if curstr not in (old,new):raise SystemExit(f'Concurrent translation change at {n}')
  if curstr!=new:
   req=urllib.request.Request(url,data=json.dumps({'data':{'id':rid,'type':'resource_translations','attributes':{'strings':{'other':new}}}},ensure_ascii=False).encode(),headers=h,method='PATCH')
   try:
    with urllib.request.urlopen(req,timeout=45) as f:status=f.status
   except Exception as e:status=getattr(e,'code',None)
  rb=get(url);verified=(rb['attributes'].get('strings') or {}).get('other','')==new
  receipts.append({'order':n,'id':rid,'before':old,'after':new,'status':status,'verified':verified,'readback':rb})
 reviews.append({'order':n,'id':rid,'source':a.get('strings',{}).get('other',''),'target_before':old,'target_after':new,'comment':comment,'manual_reviewed':True,'transifex_review_flag_unchanged':True})
if len(reviews)!=120:raise SystemExit(f'Expected 120 rows, got {len(reviews)}')
(b/'review-360-479.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-360-479.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(reviews),'changed',len(receipts),'readback_verified',sum(x['verified'] for x in receipts))
