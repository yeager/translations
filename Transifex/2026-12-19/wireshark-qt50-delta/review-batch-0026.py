import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0026-current.json').read_text())
fixes={
1257:{'other':'I/O-grafer'},
1258:{'other':'Spara som…'},
1283:{'other':'%1 I/O-grafer: %2'},
1288:{'other':'Håll pekaren över grafen för att visa detaljer.'},
1293:{'other':'Släpp musknappen för att zooma, x = %1 till %2, y = %3 till %4'},
1294:{'other':'Det går inte att markera intervallet.'},
1296:{'other':'%1 intervall  '},
1297:{'other':'Flytta till övre vänstra hörnet'},
1298:{'other':'Flytta till övre mitten'},
1299:{'other':'Flytta till övre högra hörnet'},
1300:{'other':'Flytta till nedre vänstra hörnet'},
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
(D/'batch-0026-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
