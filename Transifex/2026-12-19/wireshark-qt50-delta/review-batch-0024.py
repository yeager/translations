import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0024-current.json').read_text())
fixes={
1158:{'other':'Visa byte i hexadecimal form'},
1159:{'other':'…som decimaltal'},
1160:{'other':'…i oktal form'},
1162:{'other':'Visa text enligt dataramens teckenkodning'},
1163:{'other':'Visa text utifrån händelsen'},
1171:{'other':'Dialogruta'},
1174:{'other':'Kör'},
1176:{'other':'Använd %1 för att köra koden.'},
1177:{'other':'Dialogruta'},
1181:{'other':'Duplicera de valda graferna.'},
1185:{'other':'Dra med musknappen.'},
1187:{'other':'Välj med musknappen.'},
1191:{'other':'Logaritmisk skala'},
1193:{'other':'<html><head/><body>\n\n<h3>Praktiska kortkommandon som sparar tid</h3>\n<table><tbody>\n\n<tr><th>+</th><td>Zooma in</td></th>\n<tr><th>-</th><td>Zooma ut</td></th>\n<tr><th>x</th><td>Zooma in längs X-axeln</td></th>\n<tr><th>X</th><td>Zooma ut längs X-axeln</td></th>\n<tr><th>y</th><td>Zooma in längs Y-axeln</td></th>\n<tr><th>Y</th><td>Zooma ut längs Y-axeln</td></th>\n<tr><th>0</th><td>Återställ grafen till ursprungsläget</td></th>\n\n<tr><th>→</th><td>Flytta 10 pixlar åt höger</td></th>\n<tr><th>←</th><td>Flytta 10 pixlar åt vänster</td></th>\n<tr><th>↑</th><td>Flytta 10 pixlar uppåt</td></th>\n<tr><th>↓</th><td>Flytta 10 pixlar nedåt</td></th>\n<tr><th><i>Skift+</i>→</th><td>Flytta 1 pixel åt höger</td></th>\n<tr><th><i>Skift+</i>←</th><td>Flytta 1 pixel åt vänster</td></th>\n<tr><th><i>Skift+</i>↑</th><td>Flytta 1 pixel uppåt</td></th>\n<tr><th><i>Skift+</i>↓</th><td>Flytta 1 pixel nedåt</td></th>\n<tr><th><i>Alt+</i>→</th><td>Flytta 100 pixlar åt höger</td></th>\n<tr><th><i>Alt+</i>←</th><td>Flytta 100 pixlar åt vänster</td></th>\n<tr><th><i>Alt+</i>↑</th><td>Flytta 100 pixlar uppåt</td></th>\n<tr><th><i>Alt+</i>↓</th><td>Flytta 100 pixlar nedåt</td></th>\n\ng<th>g</th><td>Gå till paketet under markören</td></th>\n\n<tr><th>z</th><td>Växla mellan musdragning och zoomning</td></th>\n<tr><th>t</th><td>Byt tidsursprung mellan fångsten och sessionen</td></th>\n<tr><th>Blanksteg</th><td>Visa/dölj hårkorset</td></th>\n\n</tbody></table>\n</body></html>'},
}
# Correct typo intentionally guarded to avoid accidentally altering structural key row.
fixes[1193]['other']=fixes[1193]['other'].replace('\n\ng<th>g</th>','\n\n<tr><th>g</th>')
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
(D/'batch-0024-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
