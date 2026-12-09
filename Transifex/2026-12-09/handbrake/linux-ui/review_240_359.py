import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
241:('Utför kodning i flera pass.\n\nAlternativet ”Bithastighet” måste vara valt. Under analysomgångarna\nsamlas statistik om videon in. I det sista kodningspasset\nanvänds statistiken för att fördela bithastigheten.','Rättar kommatering och ersätter den tunga sammansättningen bithastighetsallokering.'),
242:('Turboanalyspass','Kompakt svensk sammansättning för HandBrakes funktionsnamn.'),
243:('Under analysomgången i en kodning med flera pass används inställningar som gör kodningen snabbare.','Ersätter det vaga uttrycket påskyndar saker.'),
244:('Justera kodarinställningarna för att balansera komprimeringseffektivitet och kodningshastighet.\n\nDetta fastställer standardinställningarna för kodaren.\nFinjusteringar, profiler, nivåer och texten med ytterligare alternativ tillämpas efter den här inställningen.\n\nVälj vanligtvis den långsammaste inställning du står ut med\nså att resultatet får bättre kvalitet eller mindre filstorlek.\n\nDra reglaget åt höger för effektivare komprimering på bekostnad av kodningshastigheten, eller åt vänster för snabbare kodning på bekostnad av komprimeringseffektiviteten.','Rättar oidiomatiska uttryck och behåller den ursprungliga styckeindelningen.'),
245:('Förinställning för kodare','Naturligare svensk ordföljd.'),
246:('Finjustera inställningarna för vanliga användningsfall.\n\nDetta kan förbättra effektiviteten för vissa egenskaper hos källmaterialet eller fastställa\nutdatafilens egenskaper. Ändringarna används efter förinställningen,\nmen före alla andra parametrar.','Rättar den oidiomatiska formuleringen optimera för.'),
248:('Minska processorns användning vid avkodning.\n\nAktivera det här om enheten har svårt att spela upp resultatet (tappade bildrutor).','Undviker CPU och det onaturliga får kämpa.'),
250:('Minimera fördröjningen mellan kodarens indata och avkodarens utdata.\n\nDet här är användbart vid direktsändning av strömmar.\n\nEftersom HandBrake inte lämpar sig för direktsändningar\nhar den här inställningen begränsad nytta.','Återger kodarens och avkodarens båda ändpunkter.'),
255:('Ytterligare alternativ:','Kort och idiomatisk svensk etikett.'),
258:('Visa alternativ för standardval av ljudspår','Förtydligar vad standardvalen avser.'),
260:('Återställ alla ljudinställningar till standardvärden','Naturligare än läs in från standard.'),
268:('Visa alternativ för standardval av undertexter','Förtydligar vad standardvalen avser.'),
269:('Återställ alla undertextinställningar till standardvärden','Naturligare än läs in från standard.'),
270:('Ta bort det markerade undertextspåret','Förtydligar vad som tas bort.'),
289:('Handling:','Bevarar kolon och naturlig svensk metadataetikett.'),
291:('Namn på den kodade filen.','Naturligare och mer kompakt svensk hjälprad.'),
293:('Målmapp för kodningsresultatet.','Tydligare syftning än din kodning.'),
295:('Valbeteende för undertexter','Kompakt svensk rubrik.'),
296:('Valbeteende för spår:','Kompakt svensk etikett.'),
306:('Lägg till ett undertextspår när standardljudet inte är på ditt föredragna språk.\n\nDet här alternativet kräver att ett språk finns i listan ”Valda språk”.','Rättar felaktig hänvisning till listan Tillgängliga språk.'),
307:('Lägg till textning för hörselskadade när den är tillgänglig','Följer etablerad svensk term i swedish-foss-terminology.'),
308:('Textning för hörselskadade är textbaserad och kan läggas till i valfritt behållarformat som ett separat undertextspår.','Följer etablerad svensk term och undviker den redundanta engelska termen.'),
309:('Namn på spår som kopieras utan omkodning','Förklarar passthrough tydligt på svenska.'),
310:('Bevara namnen på källspåren','Naturligare svensk formulering.'),
312:('Ange hur inbränning av undertexter ska hanteras.\n\nInbrända undertexter ingår i videobilden och kan inte stängas av under uppspelning.\nEndast ett undertextspår kan brännas in. Om flera spår krockar används det först valda.','Rättar antal och syftning och använder stängas av för UI-funktionen.'),
313:('Inbränning för spelare som saknar stöd*:','Deficient avser här spelare utan stöd för undertexter.'),
315:('Bränn det först valda DVD-undertextspåret. Alla andra DVD-undertextspår tas bort.\nAnvänd det här alternativet om spelarprogrammet eller enheten saknar stöd för DVD-undertexter.\n\nEndast ett undertextspår kan brännas in. Om flera spår krockar används det först valda.','Rättar saknat spår, grammatik och uttrycket vinner det först valda.'),
317:('Bränn det först valda Blu-ray-undertextspåret. Alla andra Blu-ray-undertextspår tas bort.\nAnvänd det här alternativet om spelarprogrammet eller enheten saknar stöd för Blu-ray-undertexter.\n\nEndast ett undertextspår kan brännas in. Om flera spår krockar används det först valda.','Rättar saknat spår, grammatik och uttrycket vinner det först valda.'),
318:('<small>* Endast ett av alternativen ovan för inbränning av undertexter används. Det översta alternativet prioriteras.</small>','Förtydligar vad som sker när flera alternativ är valda.'),
319:('Endast ett undertextspår kan brännas in. Om flera spår krockar används det först valda.','Rättar uttrycket det först valda vinner.'),
321:('Välj vilka ljudspår från källmaterialet som ska användas.','Bevarar pluralformen tracks.'),
350:('Reservläge för ljudgenomströmning:','Gör reservfunktionen tydligare.'),
351:('Ange vilken ljudkodek som ska användas om inget spår kan överföras utan omkodning.','Förklarar passthru semantiskt i stället för ordagrant.'),
355:('Inställningar för ljudkodaren för varje valt spår:','Bevarar encoder som saknades i den gamla översättningen.'),
356:('Varje valt källspår kodas med alla valda kodare.','Kompakt instruktion med naturlig svensk ordföljd.'),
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
 if not 240<=n<360:continue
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
(b/'review-240-359.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-240-359.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(reviews),'changed',len(receipts),'readback_verified',sum(x['verified'] for x in receipts))
