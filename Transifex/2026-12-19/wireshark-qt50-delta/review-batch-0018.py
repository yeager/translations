import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0018-current.json').read_text())
fixes={
855:'C-arrayer – byte (*.c, *.h)',
856:'Dialogruta',
858:'Unika',
860:'Söker efter objekt',
862:'Visa endast poster som innehåller den här strängen',
864:'Spara visade objekt',
870:'Spara objekt som…',
874:'Spara alla objekt i…',
880:'Dialogruta',
884:'Ladda om data',
885:'Lägg till anpassade data',
895:'OK',
898:'Extcap-hjälp saknas',
899:'Hjälp för extcap-gränssnittet %1 kan inte hittas. Angiven fil: %2',
}
T=next(x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/';review=[];writes=0
for row in rows:
 sid=row['resource_string_id'];tid=row['translation_id'];q=s.get(base+'resource_strings/'+sid,timeout=45);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']:raise RuntimeError('Source changed '+sid)
 before=row['target'];wanted={'other':fixes[row['order']]} if row['order'] in fixes else before
 if wanted!=before:
  x=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);x.raise_for_status();writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError('Readback mismatch '+str(row['order']))
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0018-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
