import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0027-current.json').read_text())
fixes={
1301:{'other':'Flytta till nedre mitten'},1302:{'other':'Flytta till nedre högra hörnet'},
1303:{'other':'Portabelt dokumentformat (*.pdf)'},
1304:{'other':'Portabel nätverksgrafik (*.png)'},
1305:{'other':'Windows-bild (*.bmp)'},
1306:{'other':'JPEG-bildformat (*.jpeg *.jpg)'},
1308:{'other':'Spara grafen som…'},
1309:{'other':'Dialogruta'},
1313:{'other':'Deltatid (ms)'},
1318:{'other':'Retur'},
1320:{'other':'<html><head/><body><p>Visa eller dölj spridningsvärden i framåtriktningen.</p></body></html>'},
1321:{'other':'Framåtspridning'},
1322:{'other':'<html><head/><body><p>Visa eller dölj skillnadsvärden i framåtriktningen.</p></body></html>'},
1323:{'other':'Framåtskillnad'},
1324:{'other':'<html><head/><body><p>Visa eller dölj spridningsvärden i returriktningen.</p></body></html>'},
1325:{'other':'Returspridning'},
1326:{'other':'<html><head/><body><p>Visa eller dölj skillnadsvärden i returriktningen.</p></body></html>'},
1327:{'other':'Returskillnad'},
1329:{'other':'Ljud'},
1330:{'other':'Spara ljuddata för båda kanalerna.'},
1331:{'other':'Ljud från framåtströmmen'},
1332:{'other':'Spara ljuddata från framåtströmmen.'},
1333:{'other':'Ljud från returströmmen'},
1334:{'other':'Spara ljuddata från returströmmen.'},
1337:{'other':'CSV för framåtströmmen'},
1338:{'other':'Spara tabellen för framåtströmmen som CSV.'},
1339:{'other':'CSV för returströmmen'},
1340:{'other':'Spara tabellen för returströmmen som CSV.'},
1343:{'other':'Gå till paketet'},
1344:{'other':'Markera motsvarande paket i paketlistan.'},
1346:{'other':'Nästa paket med problem'},
1347:{'other':'Gå till nästa paket med problem.'},
1350:{'other':'Det gick inte att spara RTP-data.'},
}
T=next(x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/';review=[];writes=0
for row in rows:
 sid=row['resource_string_id'];tid=row['translation_id'];q=s.get(base+'resource_strings/'+sid,timeout=45);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']:raise RuntimeError('Source changed '+sid)
 before=row['target'];wanted=fixes.get(row['order'],before)
 if wanted!=before:
  x=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);x.raise_for_status();writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError('Readback mismatch '+str(row['order']))
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0027-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
