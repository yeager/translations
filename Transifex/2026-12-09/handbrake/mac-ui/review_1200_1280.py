import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={1203:('Filter:','Svensk rubrikform.'),1204:('Endast tvingade undertexter','Gör betydelsen tydlig.'),1205:('Främmande ljudsökning','Följer etablerad HandBrake-term.'),1217:('LapSharp','Bevarar filtermodellens versalisering.'),1224:('Multiplexning…','Använder svensk teknisk term.'),1240:('Intervall:','Bättre term för kodningsintervall.'),1241:('Samma som källan','Bestämd form.'),1242:('Samma som källans bildfrekvens (konstant)','Bestämd form.'),1243:('Samma som källans bildfrekvens (variabel)','Bestämd form.'),1244:('Söker igenom titel %1$d av %2$d, förhandsvisning %3$d…','Korrekt betydelse av scan.'),1245:('Söker igenom titel %1$d av %2$d…','Korrekt betydelse av scan.'),1246:('Söker efter startpunkt:  %.2f %%','Naturligare verb.'),1256:('Filnamnet får inte innehålla snedstrecket /.','Gör tecknet begripligt.'),1257:('Förinställningen ”%@” kunde inte importeras.','Använder svenska citattecken.'),1264:('Finjustering: ','Översätter Tune som inställningskategori.'),1268:('Videoalternativ:','Korrekt sammansättning.'),}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for n in range(1200,1281):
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
if len(reviews)!=81:raise SystemExit(f'Expected 81 rows, got {len(reviews)}')
if any(not r['verified'] for r in receipts):raise SystemExit('API readback verification failed')
(b/'review-1200-1280.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-1200-1280.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(reviews),'changed',len(receipts),'verified',sum(x['verified'] for x in receipts))
