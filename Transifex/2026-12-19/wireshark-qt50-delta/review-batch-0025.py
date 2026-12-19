import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0025-current.json').read_text())
fixes={
1201:{'other':'Flytta 10 pixlar uppåt'},1203:{'other':'Flytta 10 pixlar åt vänster'},1205:{'other':'Flytta 10 pixlar åt höger'},1207:{'other':'Flytta 10 pixlar nedåt'},
1209:{'other':'Flytta 1 pixel uppåt'},1211:{'other':'Flytta 1 pixel åt vänster'},1213:{'other':'Flytta 1 pixel åt höger'},1215:{'other':'Flytta 1 pixel nedåt'},1216:{'other':'Flytta 1 pixel nedåt'},
1218:{'other':'Flytta 100 pixlar uppåt'},1219:{'other':'Alt+upp'},1220:{'other':'Flytta 100 pixlar åt vänster'},1221:{'other':'Alt+vänster'},1222:{'other':'Flytta 100 pixlar åt höger'},1223:{'other':'Alt+höger'},1224:{'other':'Flytta 100 pixlar nedåt'},1225:{'other':'Alt+ned'},
1227:{'other':'Gå till paketet under markören'},1230:{'other':'Växla mellan att dra och zooma med musen'},1232:{'other':'Fångstens/sessionens tidsursprung'},1233:{'other':'Växla mellan fångstens och sessionens tidsursprung'},1235:{'other':'Växla X-axeln mellan relativ tid och klockslag'},1238:{'other':'Växla algoritm för glidande medelvärde mellan EWMA och SMA'},1240:{'other':'Visa/dölj hårkorset'},1242:{'other':'Teckenförklaring'},1243:{'other':'Visa/dölj teckenförklaringen'},1244:{'other':'Zooma in längs X-axeln'},1246:{'other':'Zooma ut längs X-axeln'},1248:{'other':'Zooma in längs Y-axeln'},1250:{'other':'Zooma ut längs Y-axeln'},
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
(D/'batch-0025-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
