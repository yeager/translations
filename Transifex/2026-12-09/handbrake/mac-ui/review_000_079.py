import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
1:('Ange en beskrivning av den nya förinställningen. Beskrivningen visas när du håller pekaren över förinställningen i listan.','Kortar den upprepade formuleringen utan att ändra instruktionen.'),
6:('Valbeteende…','Använder typografisk ellips.'),
8:('Högsta tillåtna lagringshöjd i bildpunkter för videon i förinställningen. Ange 0 för obegränsad höjd.','Gör den tekniska innebörden tydlig och använder imperativ.'),
11:('Ny kategori…','Använder typografisk ellips.'),
14:('Valbeteendet avgör vilka spår och inställningar som används när förinställningen väljs.','Idiomatisk formulering.'),
15:('Bildstorlek styr hur videons dimensioner används när förinställningen väljs.\n\nIngen använder de aktuella dimensionerna.\n\nAnpassad låter dig ange en maximal bredd och/eller höjd.\n\nKällans maximala dimensioner använder hela dimensionerna från varje källa.','Återställer styckeindelningen och gör varje val begripligt.'),
18:('Högsta tillåtna lagringsbredd i bildpunkter för videon i förinställningen. Ange 0 för obegränsad bredd.','Gör innebörden tydlig och använder imperativ.'),
21:('Valbeteendet avgör vilka spår och inställningar som används när förinställningen väljs.','Idiomatisk formulering.'),
22:('Upplösningsgräns låter dig ange en maximal bredd och/eller höjd.','Byter det mindre idiomatiska tillåter dig.'),
36:('Nedmixningstyp. Styr hur flerkanalsljud mixas ned till färre kanaler eller om originalkanalerna bevaras.\n\nDolby Surround och Dolby Pro Logic II konverterar flerkanalsljud till stereo och matriskodar ytterligare kanaler för surroundåtergivning på kompatibel utrustning, samtidigt som stereokompatibiliteten bevaras.','Använder nedmixning konsekvent och bevarar styckeindelningen.'),
41:('Samplingsfrekvens för ljud i kilohertz (kHz). Auto rekommenderas.','Gör hjälptexten mer idiomatisk.'),
43:('Ljudets bithastighet i kilobit per sekund (kbit/s). Lägre värden försämrar ljudkvaliteten. Högre värden använder mer data och kan vara mindre kompatibla.','Svenska enhetsförkortningen och tydligare jämförelser.'),
47:('Lista över ljudspår. Spårval och inställningar läses in från den valda förinställningen och kan ändras i dialogrutan Valbeteende för ljudspår.','Förenklar sammansatta uttryck.'),
60:('Dynamisk omfångskomprimering. Minskar skillnaden i volym mellan starka och svaga ljud. Gäller bara AC-3-källspår när de kodas om till ett annat format.\n\n0: Tillämpa inte DRC.\n1: Tillämpa DRC enligt komprimeringsanvisningarna i källspåret.\n\nVärden över 1 höjer volymen för svaga ljud ytterligare. Värden över 2,5 behövs vanligtvis inte och kan orsaka hörbar förvrängning.','Korrigerar ordval och gör den tekniska beskrivningen naturlig.'),
68:('Läs in ljudspårslistan igen med det konfigurerade valbeteendet.','Undviker den tvetydiga formuleringen Läs om.'),
70:('Dynamisk omfångskomprimering. Minskar skillnaden i volym mellan starka och svaga ljud. Gäller bara AC-3-källspår när de kodas om till ett annat format.\n\n0: Tillämpa inte DRC.\n1: Tillämpa DRC enligt komprimeringsanvisningarna i källspåret.\n\nVärden över 1 höjer volymen för svaga ljud ytterligare. Värden över 2,5 behövs vanligtvis inte och kan orsaka hörbar förvrängning.','Korrigerar ordval och gör den tekniska beskrivningen naturlig.'),
73:('Aktivera det här om din uppspelningsenhet har stöd för TrueHD. Då går det att välja genomströmning av TrueHD när automatiskt val av genomströmning är aktiverat.','Rättar den oidiomatiska Då kan konstruktionen.'),
78:('OK','Följer svensk skrivpraxis för knappen.'),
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
 a=src['attributes'];n=a['strings'].get('order',a.get('order',a.get('position',-1)))
 # Resource API order is not exposed consistently: retain the downloaded sequence.
 n=S.index(src)
 if not 0<=n<80:continue
 sid=src['id'];rid=sid+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid;old=(ts[sid]['attributes'].get('strings') or {}).get('other','');new,comment=M.get(n,(old,''));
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
(b/'review-000-079.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-000-079.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
