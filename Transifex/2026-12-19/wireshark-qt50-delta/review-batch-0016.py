import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0016-current.json').read_text())
fixes={
756:'Dialogruta',
757:'Om du inaktiverar ett protokoll visas inte protokollen på högre nivå.',
760:'Aktivera alla',
761:'Inaktivera alla',
779:'Sända paket',
780:'Sända byte',
781:'Mottagna paket',
782:'Mottagna byte',
790:'Andel paket i filtret (%)',
794:'Spara som…',
797:'Dölj aggregerade ändpunkter',
798:'Dölj aggregerade IPv4-ändpunkter (se undernätsfilen och IPv4-inställningarna).',
799:'Det gick inte att spara kartfilen %1.',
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
(D/'batch-0016-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
