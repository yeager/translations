import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0028-current.json').read_text())
fixes={
1352:{'other':' G: gå till paketet, N: nästa paket med problem'},
1353:{'other':'Portabelt dokumentformat (*.pdf)'},1354:{'other':'Portabel nätverksgrafik (*.png)'},1355:{'other':'Windows-bild (*.bmp)'},1356:{'other':'JPEG-bildformat (*.jpeg *.jpg)'},
1357:{'other':'Spara grafen som…'},
1358:{'other':'Det går inte att spara filen: de infångade paketen har fel längd.'},
1359:{'other':'Det går inte att spara filen: ett in- och utmatningsfel inträffade.'},
1360:{'other':'Spara ljud från den framåtriktade strömmen'},
1361:{'other':'Spara ljud från returströmmen'},
1362:{'other':'Spara ljud'},
1364:{'other':';;Rådata (*.raw)'},
1366:{'other':'Det går inte att spara i det formatet.'},
1367:{'other':'Det gick inte att spara %1.'},
1368:{'other':'Sparar %1…'},
1370:{'other':'Spara CSV för den framåtriktade strömmen'},
1371:{'other':'Spara CSV för returströmmen'},
1372:{'other':'Spara CSV'},
1373:{'other':'Kommaseparerade värden (*.csv)'},
1375:{'other':'Ange namnet på textfilen som ska importeras.'},
1376:{'other':'Välj textfilen som ska importeras.'},
1377:{'other':'Bläddra…'},
1378:{'other':'Hexdump'},
1379:{'other':'Importera en standardhexdump som exporterats från Wireshark'},
1380:{'other':'Förskjutningarna i textfilen anges med oktal notation'},
1382:{'other':'Förskjutningar:'},
1383:{'other':'Förskjutningarna i textfilen anges med hexadecimal notation'},
1385:{'other':'Förskjutningarna i textfilen anges med decimal notation'},
1381:{'other':'Oktal'},1384:{'other':'Hexadecimal'},1386:{'other':'Decimal'},
1387:{'other':'Riktningsmarkering'},
1388:{'other':'<html><head/><body><p>Om extra bearbetning ska göras för att hitta början på ASCII-representationen i slutet av en rad med hexadecimala byte och ASCII, även när ASCII-texten ser ut som hexadecimala byte.</p><p>Aktivera inte detta om hexdumpen inte innehåller ASCII.</p></body></html>'},
1391:{'other':'Reguljärt uttryck för paketformat'},
1392:{'other':'Det här är regexHintLabel och den kommer att ställas in på default_regex_hint.'},
1394:{'other':'Hur data kodas'},
1395:{'other':'Exempel på kodningsuttryck'},
1396:{'other':'Tecken som anger inkommande paket'},
1398:{'other':'Tecken som anger utgående paket'},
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
(D/'batch-0028-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
