import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={320:('Fyll ut nedtill','Korrekt åtgärdsform.'),321:('Kantens bredd nedtill i bildpunkter','Naturligare hjälptext.'),328:('Anpassad kantfärg (engelskt färgnamn eller värde på formen 0xRRGGBB)','Förklarar formatkravet naturligt.'),331:('Fyll ut till höger','Korrekt åtgärdsform.'),332:('Kantens bredd till höger i bildpunkter','Naturligare hjälptext.'),342:('Rotera bilden medurs i steg om 90°','Kort och tydlig formulering.'),343:('Använd den högsta upplösning som tillåts av inställningarna ovan','Naturligare formulering.'),347:('Fyll ut till vänster','Korrekt åtgärdsform.'),354:('Kantens bredd till vänster i bildpunkter','Naturligare hjälptext.'),356:('Pixelproportionens nämnare','Följer etablerad HandBrake-term.'),357:('Pixelproportionen anger bildpunkternas form.\n\nFörhållandet 1:1 ger kvadratiska bildpunkter. Övriga värden ger rektangulära bildpunkter.\nUppspelningsprogram skalar bilden för att uppnå det angivna bildförhållandet.','Rättar stavfel och använder etablerad term.'),360:('Höjd (svarta fält upptill och nedtill)','Förklarar letterbox på naturlig svenska.'),367:('Om visningsstorleken ändras sträcks videon ut.','Korrekt.'),374:('Så här tillämpas beskärningsinställningarna','Naturlig rubrikform.'),376:('Anamorfisk bild möjliggör valfri lagringsstorlek samtidigt som det ursprungliga bildförhållandet bevaras vid uppspelning.\n\nAutomatisk maximerar lagringsupplösningen och bevarar samtidigt det ursprungliga visningsbildförhållandet. Rekommenderas.\n\nIngen inaktiverar anamorfisk bild. Videons lagrings- och visningsdimensioner blir då identiska. Används bara för kompatibilitet med vissa äldre enheter.\n\nAnpassad låter dig ange alla parametrar manuellt. Det är användbart för att korrigera felaktigt visningsbildförhållande i källan och för yrkesanvändare som behöver avancerad kontroll vid efterbearbetning.','Återställer styckeindelningen och förklarar alternativen på naturlig svenska.'),377:('Beskär högerkant','Använder tydlig svensk riktning.'),378:('Beskärning av högerkanten i bildpunkter','Naturligare formulering.'),380:('Vänder (speglar) bilden kring den horisontella axeln','Naturligare preposition.'),383:('Fyll ut nedtill','Korrekt åtgärdsform.'),387:('Avsluta direktförhandsvisning','Naturlig åtgärdsform.'),388:('Stäng spelaren och återgå till förhandsvisningarna av stillbilder.','Tydlig och idiomatisk instruktion.'),393:('Val av spår','Naturligare rubrik.'),394:('Aktivera eller inaktivera spår','Korrekt.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(320,400):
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
(b/'review-320-399.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-320-399.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
