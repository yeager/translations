import json,requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
p=Path(__file__).with_name('batch-0006-current.json'); rows=json.loads(p.read_text())
fixes={
251:'Hashvärde (SHA-1)',
254:'Maxlängd per paket (snaplen)',
256:'Fångstens starttid',
257:'Första paketet',
258:'Sista paketet',
259:'Fångstens sluttid',
261:'Förfluten tid (från första till sista paketet)',
262:'Fångstens varaktighet',
264:'Fångst',
266:'Operativsystem',
271:'Tappade paket',
274:'Maximal paketstorlek (snaplen)',
279:'Hemligheter för dekryptering',
284:'Fångade',
285:'Visade',
286:'Markerade',
289:'Genomsnittlig paketfrekvens (paket/s)',
292:'Genomsnittlig datahastighet (byte/s)',
293:'Genomsnittlig bithastighet (bit/s)',
297:'Fält för fångstfilter',
299:'Spara det här filtret',
300:'Ta bort det här filtret',
}
review=[]
for row in rows:
 tid=row['translation_id']; before=row['target']; wanted=({'other':fixes[row['order']]} if row['order'] in fixes else None)
 if wanted:
  u=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);u.raise_for_status()
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if wanted and target!=wanted:raise RuntimeError(f'Readback mismatch {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0006-reviewed.json');out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
