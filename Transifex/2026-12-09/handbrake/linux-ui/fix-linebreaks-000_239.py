import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;r=json.loads((b/'review-000-239.json').read_text())
M={
52:'Ange standardundertextspår.\n\nDe flesta uppspelare visar automatiskt det här spåret\nnär videon spelas upp.\n\nDetta är användbart när du vill skapa ett\n”tvingat” spår i utdata.',
54:'Använd endast undertexter som markerats\nsom tvingade i källans undertextspår.\n\nTvingade undertexter visas oftast\nunder scener där någon talar ett\nfrämmande språk.',
56:'Lägg till eller dra ifrån ett antal millisekunder\nvid undertextspårets start.\n\nStarttiden för en extern SRT-fil\nsammanfaller ofta inte med videons start.\nDen här inställningen synkroniserar filerna.',
58:'Källans undertextspår\n\nDu kan välja valfritt undertextspår som\nidentifieras i källfilen.\n\nDet finns också ett särskilt spåralternativ:\n”Sökning efter främmande språk”. Det lägger till\nett extra kodningspass som söker efter undertexter\nsom kan höra till scener på främmande språk.\nAnvänd det helst tillsammans med alternativet\n”Tvingad”.',
74:'Markera den valda posten i kön som väntande.\nKöjobbet återställs till väntande och kan köras igen.',
112:'Ange titeln som ska kodas.\nSom standard väljs den längsta titeln.\nDen är ofta huvudtiteln på en DVD-skiva.',
126:'Läs in inställningarna för den valda förinställningen igen.\nAlla ändringar går förlorade.',
134:'Justerar starttidsstämplarna för alla ljud- och videoströmmar genom att infoga tomma bildrutor eller ta bort bildrutor.\n\nDet kan förbättra synkroniseringen av ljud och bild i spelare\nsom inte följer MP4-redigeringslistor.',
169:'Pixelproportionen anger pixlarnas form.\n\nEtt förhållande på 1:1 ger kvadratiska pixlar. Andra värden ger rektangulära pixlar.\nUppspelare skalar bilden så att den får det angivna bildförhållandet.',
171:'Pixelproportionen anger pixlarnas form.\nEtt förhållande på 1:1 ger kvadratiska pixlar. Andra värden ger rektangulära pixlar.\nUppspelare skalar bilden så att den får det angivna bildförhållandet.',
173:'Detta är bredden som videon lagras med.\nDe faktiska visningsmåtten blir annorlunda om pixelproportionen inte är 1:1.',
175:'Detta är höjden som videon lagras med.\nDe faktiska visningsmåtten blir annorlunda om pixelproportionen inte är 1:1.',
194:'Filtret tar bort kamningsartefakter som uppstår vid telecine.\n\nTelecine omvandlar filmens bildfrekvens från 24 fps till NTSC-videons 30 fps.',
198:'Anpassat format för strängen med inställningar för sammanflätningsidentifiering:\n\nMode:Spatial Metric:Motion Thresh:Spatial Thresh:Mask Filter Mode:\nBlock Thresh: Block Width: Block Height',
201:'Välj filteralternativ för Decomb eller avflätning.\n\nDecomb-filtret stöder flera interpoleringsalgoritmer.\nAvflätningsfiltret använder den klassiska avflätaren YADIF.',
203:'Avblockeringsfiltret tar bort en vanlig typ av komprimeringsartefakt.\nOm källan har blockighet kan filtret hjälpa till att minska den.',
208:'Brusreduceringsfiltret minskar eller tar bort synligt brus och kornighet.\nFilmkorn och andra högfrekventa bruskomponenter är svåra att komprimera.\nNär filtret används på sådant material kan filerna bli mindre.',
209:'Brusreduceringsfiltret minskar eller tar bort synligt brus och kornighet.\nFilmkorn och andra högfrekventa bruskomponenter är svåra att komprimera.\nNär filtret används på sådant material kan filerna bli mindre.',
229:'Aktiverar variabel bildfrekvens med ett högsta värde\nsom bestäms av inställningen för bildfrekvens.\n\nVFR fungerar inte med alla spelare.',
239:'Ange genomsnittlig bithastighet.\n\nDen momentana bithastigheten kan vara mycket högre eller lägre.\nÖver längre tid är genomsnittet det värde som anges här.\nBegränsa den momentana bithastigheten med x264-inställningarna vbv-bufsize och vbv-maxrate.',
}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rec=[]
for x in r:
 n=x['order']
 if n not in M:continue
 old=x['target_after'];new=M[n];url='https://rest.api.transifex.com/resource_translations/'+x['id']
 with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:cur=json.load(f)['data']['attributes']['strings'].get('other','')
 if cur not in (old,new):raise SystemExit(f'Concurrent translation change {n}')
 status='unchanged'
 if cur!=new:
  req=urllib.request.Request(url,data=json.dumps({'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}},ensure_ascii=False).encode(),headers=h,method='PATCH')
  with urllib.request.urlopen(req,timeout=45) as f:status=f.status
 with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:rb=json.load(f)['data']
 ok=rb['attributes']['strings'].get('other')==new
 x['target_after']=new;x['comment']='Preserves source line breaks and improves reading in the multiline help text. '+x['comment']
 rec.append({'order':n,'id':x['id'],'before':old,'after':new,'status':status,'verified':ok,'readback':rb})
if len(rec)!=20:raise SystemExit(f'Expected 20 rows, got {len(rec)}')
(b/'review-000-239.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-linebreaks.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print('linebreak corrections',len(rec),'verified',sum(x['verified'] for x in rec))
