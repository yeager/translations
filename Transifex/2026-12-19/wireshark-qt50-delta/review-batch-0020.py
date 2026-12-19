import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0020-current.json').read_text())
fixes={
951:'Spara det här filtret',
952:'Ta bort det här filtret',
954:'Inställningar för filterknappar…',
957:'Tillämpa det här filtret',
958:'Senaste filtren',
959:'Det här filtret ärvs från en överordnad profil. Ta bort det där.',
961:'Inställningar för filterknappar…',
963:'Ange en beskrivning för filterknappen',
965:'Ange ett filteruttryck som ska tillämpas',
967:'Ange en kommentar för filterknappen',
971:'Inställningar för filterknappar…',
973:'Inaktivera',
977:'Makrouttryck',
983:'Sökning med reguljärt uttryck',
997:'Spara %1 regler som…',
1000:'Det går inte att spara %1',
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
(D/'batch-0020-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
