import json,requests
from pathlib import Path
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
rows=json.loads((D/'batch-0012-current.json').read_text())
fixes={
551:'Kopiera paketdata som text (UTF-8).',
553:'Kopiera paketdata som text (ASCII).',
554:'Kopiera paketdata som hex-ström.',
556:'Kopiera paketdata som Base64-kodad sträng.',
557:'Kopiera paketdata som MIME-data av typen application/octet-stream.',
558:'Paketdata',
559:'Visar det valda paketets rådata i hexadecimal form och ASCII.',
562:'Paketanteckningar sparas inte och går förlorade när paketfångsten stängs.',
564:'Välj först minst en byte.',
568:'Startbyte har angetts: %1',
570:'Startbyte (absolut): %1\nSlutbyte (absolut): %2\nAvstånd (absolut, byte): %3\nAvstånd (med tecken, byte): %4',
576:'\nI förhållande till referensen: ej tillämpligt (utanför referensintervallet)',
577:'Beräkna förskjutningen',
578:'Förskjutningsmarkeringarna har rensats.',
579:'Ändra hur protokollet avkodas.',
580:'Ta bort de markerade avkodningsbeteendena.',
581:'Kopiera det här avkodningsbeteendet.',
582:'Rensa alla avkodningsbeteenden.',
583:'Avkoda som…',
584:'Matcha med det här fältet',
585:'Ändra beteendet när fältet matchar det här värdet',
586:'Fälttyp (och bas, om det är ett heltal)',
587:'Aktuellt beteende för ”Avkoda som”',
588:'Standardbeteende för ”Avkoda som”',
599:'DIS-signalens ljuddata är inte tillgängliga för uppspelning.',
600:'Det går inte att avkoda DIS-ljuddata i den här strömmen.',
}
review=[];writes=0
for row in rows:
 sid=row['resource_string_id'];tid=row['translation_id'];q=s.get(base+'resource_strings/'+sid,timeout=45);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']:raise RuntimeError(f'Source changed: {sid}')
 before=row['target'];wanted=({'other':fixes[row['order']]} if row['order'] in fixes else before)
 if wanted!=before:
  x=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);x.raise_for_status();writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError(f'Readback mismatch row {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0012-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
