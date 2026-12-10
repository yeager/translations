import json
from pathlib import Path
import requests
D=Path(__file__).parent;p=Path.home()/'.config/l10n/transifex.env';env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
base='https://rest.api.transifex.com/resource_translations';H={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
changes={
1512:('Fel: appnyckel, apphemlighet och Dropbox-kod krävs för Dropbox-kataloger','Termbankens rekommenderade bindestreck i App-nyckel och App-hemlighet.'),
1519:('Lägg musiken i %s i Dropbox. Sökvägen nedan är en mapp inuti den','Behåll den korta hjälpinstruktionen och undvik slutpunkt som saknas i källan.'),
1520:('Appnamn','Fältnamn; versal följer övriga rubriker.'),
1522:('Kopiera app-nyckeln och app-hemligheten från fliken %s hit','Följ termbankens App-nyckel-form och svenska sammansättningar.'),
1523:('App-nyckel','Följer godkänd termbanksform.'),
1524:('App-hemlighet','Följer godkänd termbanksform.'),
1527:('Formuläret har löpt ut. Börja om','Behåll intern meningsgräns men ta bort slutpunkt som saknas i källan.'),
1538:('Dropbox-katalogen är inte ansluten. Klicka på ”Anslut till Dropbox” på dess rad','Behåll instruktionen utan extra slutpunkt.'),
1539:('Dropbox accepterar inte längre den här katalogen (%s). Klicka på ”Anslut till Dropbox” på dess rad för att ge Ampache åtkomst igen','Behåll instruktionen utan extra slutpunkt.'),
1866:('Lägg till och godkänn saknade album från favoritartister. Inget söks efter eller hämtas','Behåll meningarna men undvik slutpunkt som saknas i källan.'),
1862:('Hoppa över albumen på önskelistan som redan finns i biblioteket','Konsekvent benämning på Ampaches önskelista.'),
1863:('Hoppa över album på önskelistan som redan finns i biblioteket','Konsekvent benämning på Ampaches önskelista.'),
1984:({'one':'Lägger %d godkänt album som aldrig har sökts efter i kön','other':'Lägger %d godkända album som aldrig har sökts efter i kön'},'Ta bort onödig motsättning och behåll pluralformerna.'),
1989:('Albumet %1$s av %2$s hittades via ”%1$s”: %3$s, %4$s','Use concise Swedish while preserving the ordered source values.'),
2083:('Albumet %1$s av %2$s hämtades från %3$s','Match source placeholder order and avoid repeated preposition.'),
2087:('Albumet %1$s av %2$s kunde inte hämtas från %3$s','Match source placeholder order and avoid repeated preposition.'),
2089:('Albumet %1$s av %2$s finns inte i komplett skick på %3$s','Use album/artist relationship naturally.'),
2091:('Öppna länken för att lägga till albumet på önskelistan igen: %s','Place the colon before the URL placeholder as in the source.'),
2200:('Visa varje mapp som slskd hittade och varför Ampache väljer eller väljer bort den','Use an active subject to make the decision logic explicit.'),
2203:('Ange MusicBrainz-utgåvegruppens ID för att jämföra antalet spår i mapparna','Use an active instruction for the field description.'),
2430:('ignorerad','Use concise status adjective consistent with terminology bank.'),
2431:('godkänd','Use concise status adjective for accepted albums.'),
}
rows=json.loads((D/'live.json').read_text());review_files=list(D.glob('review-new-*.json'));updated=[]
for order,(spec,reason) in changes.items():
 u=next(x for x in rows if x['appearance_order']==order);source=u.get('source') or {}; before=u.get('translation') or {};target=spec if isinstance(spec,dict) else {k:spec for k in source};rid=u['id']
 q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes'];live=attrs.get('strings') or {}
 if live not in (before,target):raise RuntimeError(f'live changed at {order}: {live!r}')
 if live!=target:
  payload={'data':{'type':'resource_translations','id':rid,'attributes':{'strings':target}}};q=requests.patch(base+'/'+rid,headers=H,json=payload,timeout=60)
  if q.status_code not in (200,201,204,409):q.raise_for_status()
  q=requests.get(base+'/'+rid,headers=H,timeout=60);q.raise_for_status();attrs=q.json()['data']['attributes']
 if (attrs.get('strings') or {})!=target:raise RuntimeError(f'readback mismatch at {order}: {attrs.get("strings")}')
 u['translation']=target;u['reviewed']=attrs.get('reviewed',False);u['proofread']=attrs.get('proofread',False);u['finalized']=attrs.get('finalized',False)
 updated.append({'id':rid,'order':order,'before':before,'after':target,'reason':reason,'api_readback':True})
 for f in review_files:
  data=json.loads(f.read_text());found=False
  for rec in data.get('rows',[]):
   if rec.get('id')==rid:
    rec['target_after']=target if 'one' in target else target.get('other','');rec['reason']=reason;rec['refined_from']=before;rec['api_readback']=True;found=True
  if found:f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(D/'live.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'refinements2.json').write_text(json.dumps(updated,ensure_ascii=False,indent=2)+'\n')
print('refined',len(updated),'API readbacks',sum(x['api_readback'] for x in updated))
