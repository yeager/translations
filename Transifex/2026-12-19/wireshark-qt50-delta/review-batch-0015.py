import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0015-current.json').read_text())
fixes={
701:'Om fältet du har valt omfattar ett byteintervall (t.ex. om du har valt ett protokoll) kan du här begränsa matchningen till ett visst byteintervall.',
702:'Intervall (förskjutning:längd)',
708:'”%1” är föråldrat; använd ”%2” i stället. Se avsnitt 6.4.8 i hjälpen för mer information.',
709:'Protokollavkodare',
710:'Ange en protokollavkodare %1',
711:'Dialogruta',
713:'Tabeller över protokollavkodare',
719:'Beskrivning av protokollavkodaren',
725:'Dialogruta',
}
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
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
(D/'batch-0015-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
