import json,requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
rows=json.loads(Path(__file__).with_name('batch-0010-current.json').read_text())
fixes={
451:'Exportera %1 färgregler',
452:'Ny färgregel',
453:'Det går inte att spara färgregler: %1',
462:'<html><head/><p>Värden visar fältens råvärden.<p>Strängar visar begripliga texter i stället för fältens råvärden. Gäller bara anpassade kolumner med fält som har värdetexter och anpassade kolumner som kan omvandlas till text.<p>Detaljer visar värden i samma format som i Paketdetaljer. Gäller bara anpassade kolumner.</p></body></html>',
469:'Visad',
474:'<html>Värden visar fältens råvärden.<p>Strängar visar begripliga texter i stället för fältens råvärden. Gäller bara anpassade kolumner med fält som har värdetexter och anpassade kolumner som kan omvandlas till text.<p>Detaljer visar värden i samma format som i Paketdetaljer. Gäller bara anpassade kolumner.</html>',
482:'Ta bort den markerade kolumnen',
484:'Ersätt kolumnerna med standardkolumnerna. Ändringen tillämpas när du väljer OK eller Verkställ; Avbryt behåller de aktuella kolumnerna.',
486:'Utdata från kompilerat filter',
491:'Fångstfilter kan inte kompileras för standardindata.',
498:'Komprimera med Zstandard',
}
review=[]
for row in rows:
 tid=row['translation_id'];before=row['target'];wanted=({'other':fixes[row['order']]} if row['order'] in fixes else None)
 if wanted:
  u=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);u.raise_for_status()
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if wanted and target!=wanted:raise RuntimeError(f'Readback mismatch {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0010-reviewed.json');out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
