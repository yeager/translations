import json,urllib.request,time,re
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
81:('Spårvalsbeteende.\n\n”Ingen” väljer som standard inga ljudspår.\n\n”Första valda språk som matchar” lägger till det första ljudspåret från källan som matchar vart och ett av de valda språken.\n\n”Alla valda språk som matchar” lägger till alla ljudspår från källan som matchar vart och ett av de valda språken.','Klargör vad alternativen innebär och bevarar styckeindelningen.'),
84:('Dynamisk omfångskomprimering. Minskar skillnaden i volym mellan starka och svaga ljud. Gäller bara AC-3-källspår när de kodas om till ett annat format.\n\n0: Tillämpa inte DRC.\n1: Tillämpa DRC enligt komprimeringsanvisningarna i källspåret.\n\nVärden över 1 höjer volymen för svaga ljud ytterligare. Värden över 2,5 behövs vanligtvis inte och kan orsaka hörbar förvrängning.','Korrigerar ordval och gör den tekniska beskrivningen naturlig.'),
94:('Ljudkodare som används om ett spår som lämpar sig för genomströmning saknas.','Gör villkoret lättare att förstå.'),
99:('Välj de språk som ska användas med inställningen Spårvalsbeteende.','Naturligare svensk formulering.'),
101:('Första valda språk som matchar','Gör alternativnamnet tydligt.'),
104:('Spårvalsbeteende:','Korrekt sammansättning.'),
106:('Samplingsfrekvens för ljud i kilohertz (kHz). Auto rekommenderas.','Idiomatisk hjälptext.'),
107:('Alla valda språk som matchar','Gör alternativnamnet tydligt.'),
113:('Spårnamn vid genomströmning','Gör betydelsen tydlig.'),
127:('Nedmixningstyp. Styr hur flerkanalsljud mixas ned till färre kanaler eller om originalkanalerna bevaras.\n\nDolby Surround och Dolby Pro Logic II konverterar flerkanalsljud till stereo och matriskodar ytterligare kanaler för surroundåtergivning på kompatibel utrustning, samtidigt som stereokompatibiliteten bevaras.','Använder nedmixning konsekvent och bevarar styckeindelningen.'),
129:('Använd endast den första kodaren för sekundära ljudspår','Förtydligar vilket ljud som avses.'),
132:('Endast det primära ljudspåret kodas med hela listan över kodare. Alla övriga ljudspår kodas bara med den första kodaren.','Tar bort onödiga kommer att-konstruktioner.'),
135:('Dynamisk omfångskomprimering. Minskar skillnaden i volym mellan starka och svaga ljud. Gäller bara AC-3-källspår när de kodas om till ett annat format.\n\n0: Tillämpa inte DRC.\n1: Tillämpa DRC enligt komprimeringsanvisningarna i källspåret.\n\nVärden över 1 höjer volymen för svaga ljud ytterligare. Värden över 2,5 behövs vanligtvis inte och kan orsaka hörbar förvrängning.','Korrigerar ordval och gör den tekniska beskrivningen naturlig.'),
139:('Ljudets bithastighet i kilobit per sekund (kbit/s). Lägre värden försämrar ljudkvaliteten. Högre värden använder mer data och kan vara mindre kompatibla.','Svenska enhetsförkortningen och tydligare jämförelser.'),
143:('Ljudkodare.','Korrekt.'),
146:('Automatisk namngivning:','Korrekt sammansättning.'),
158:('Exportera listan över kapitelnamn till en CSV-fil.','Naturlig formulering.'),
159:('Lägg till ett spår med kapitelmarkörer i videon.','Naturligare svensk formulering.'),
}
pattern=re.compile(r'^Aktivera detta om din uppspelningsenhet har stöd för (.+?)\. Då kan (.+?)-genomströmning väljas när automatiskt genomströmningsval är aktiverat\.$')
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(80,160):
 src=S[n];a=src['attributes'];sid=src['id'];rid=sid+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid;old=(ts[sid]['attributes'].get('strings') or {}).get('other','');comment='';new=old
 if n in M:new,comment=M[n]
 else:
  m=pattern.match(old)
  if m:
   codec=m.group(1);new=f'Aktivera det här om din uppspelningsenhet har stöd för {codec}. Då går det att välja genomströmning av {codec} när automatiskt val av genomströmning är aktiverat.';comment='Gör den återkommande codec-hjälptexten idiomatisk och konsekvent.'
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
(b/'review-080-159.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-080-159.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
