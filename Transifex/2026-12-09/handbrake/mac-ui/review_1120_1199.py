import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={1120:('Du kodar just nu. Vad vill du göra?','Naturligare formulering.'),1121:('Den här åtgärden går inte att ångra.','Idiomatisk formulering.'),1122:('Du har valt att stänga av datorn när kodningen är klar. Gå till HandBrake-inställningarna om du vill inaktivera avstängningen.','Naturligare och tydligare.'),1123:('Du har valt att försätta datorn i viloläge när kodningen är klar. Gå till HandBrake-inställningarna om du vill inaktivera viloläget.','Naturligare och tydligare.'),1124:('Du behöver frigöra mer utrymme på måldisken.','Naturligare formulering.'),1125:('Måldisken är nästan full.','Naturligare formulering.'),1128:('Filmen går förlorad om du inte fortsätter kodningen.','Kortare och tydligare.'),1129:('Kön är klar!','Naturlig status.'),1134:(' (%1$.2f bilder/s, genomsnitt %2$.2f bilder/s, klar om %3$@)','Använder svensk enhetsform.'),1135:(' (klar om %@)','Naturlig ETA-text.'),1137:(' bilder/s CFR','Svensk enhetsform.'),1138:(' bilder/s PFR','Svensk enhetsform.'),1146:('%d kbit/s','Svensk enhetsförkortning.'),1151:('+ %lu ytterligare undertextspår','Korrigerar svensk term.'),1152:('+ 1 ytterligare ljudspår','Korrekt.'),1153:('+ 1 ytterligare undertextspår','Korrigerar svensk term.'),1157:(', %d undertextspår','Korrigerar svensk term.'),1158:(', 1 ljudspår','Korrekt.'),1159:(', 1 undertextspår','Korrigerar svensk term.'),1160:(', Synkronisering av start för ljud och bild','Förklarar A/V på svenska.'),1164:(', Beskärning: %1$@ %2$d/%3$d/%4$d/%5$d','Gör etiketten till substantiv.'),1167:('1 pass för främmande ljudsökning – ','Följer etablerad HandBrake-term.'),1186:('Kamningsdetektering','Använder etablerad teknisk term.'),1192:('Avkamning','Översätter filterfunktionen.'),1198:('Avtelecine','Översätter den etablerade videofilterfunktionen.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(1120,1200):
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
(b/'review-1120-1199.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-1120-1199.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
