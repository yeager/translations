import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={960:('Ljudvalsbeteende','Naturlig sammansättning.'),961:('Genomsnittlig bithastighet (kbit/s)','Svensk enhetsförkortning.'),965:('Avbryt kodningen','Bestämd form.'),966:('Avbryt sökningen','Korrekt betydelse av scan.'),967:('Avbryt sökningen efter källan','Korrekt betydelse av scan.'),972:('Konstant kvalitet anpassar bithastigheten så att bildkvaliteten håller sig jämn genom hela videon.\n\nFlytta kvalitetsreglaget åt höger för att öka kvaliteten eller åt vänster för att minska den, i steg om 1–2.','Förtydligar sambandet och förenklar stegintervallet.'),973:('Fortsätt kodningen','Bestämd form.'),975:('Creation-Date','Fältidentifierare lämnas oförändrad.'),976:('Creation-Time','Fältidentifierare lämnas oförändrad.'),982:('Detaljer','Korrekt översättning.'),986:('Klar','Korrekt och naturlig status.'),987:('Kodningen avbröts','Naturlig statusfras.'),988:('Kodningen är klar','Naturlig statusfras.'),989:('Kodningen misslyckades','Naturlig statusfras.'),990:('Redo för kodning','Korrekt status.'),992:('Kodare','Korrekt.'),993:('Kodar %lu jobb','Naturlig pågående status.'),994:('Kodningsjobb: %@','Naturlig rubrik.'),995:('Avslutades:','Naturlig status.'),1003:('HandBrake kan inte öppna förhandsvisningen.','Korrekt.'),1004:('HandBrake kan inte spela upp den här kombinationen av video-, ljud- och behållarformat. Vill du öppna den i en extern mediaspelare?','Korrekt svensk terminologi.'),1005:('HandBrake saknar behörighet att skriva till den här mappen. Klicka på ”Tillåt” för att ge HandBrake skrivbehörighet.','Undviker upprepning och använder svenska citattecken.'),1008:('Om du avslutar HandBrake läses den pågående kodningen in i kön nästa gång programmet startas. Vill du avsluta ändå?','Gör villkorsmeningen tydligare.'),1012:('Fortsätt kodningen','Bestämd form.'),1014:('Modification-Date','Fältidentifierare lämnas oförändrad.'),1015:('Modification-Time','Fältidentifierare lämnas oförändrad.'),1021:('Ingen giltig källa hittades','Korrekt.'),1022:('Ingen kodning väntar','Naturlig status.'),1027:('En eller flera filer finns redan. Vill du skriva över dem?','Korrigerar syftning till plural.'),1029:('Öppna i extern mediaspelare','Tydlig term.'),1031:('Pausa','Svensk imperativform.'),1032:('Pausa kodningen','Bestämd form.'),1033:('Pausa/återuppta kodningen','Enhetlig versalisering.'),1034:('Pausad tid:','Korrekt.'),1035:('Maximal bildfrekvens (VFR)','Korrekt term.'),1036:('Utför uppgifter för de valda objekten','Naturligare instruktion.'),1037:('Spela upp/pausa','Enhetlig versalisering.'),1039:('Observera att HandBrake inte har stöd för att ta bort kopieringsskydd från DVD-skivor. Om du vill kan du använda ett annat program från tredje part för det. Varningen visas bara en gång per programstart.','Förenklar den långa varningstexten och gör den naturlig.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(960,1040):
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
(b/'review-960-1039.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-960-1039.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
