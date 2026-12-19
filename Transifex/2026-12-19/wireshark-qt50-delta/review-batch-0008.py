import json,requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
rows=json.loads(Path(__file__).with_name('batch-0008-current.json').read_text())
fixes={
352:'<html><head/><body><p>Datum och tid före filindexnumret. Då sorteras filerna efter när de skapades och filer från samma omgång hamnar nära varandra.</p></body></html>',
354:'<html><head/><body><p>Filindexnumret före datum och tid. Det här är Wiresharks historiska ordning.</p></body></html>',
355:'Skapa ett nytt bokmärke för gränssnittet.',
356:'Ta bort det här bokmärket för gränssnittet.',
358:'Sökvägar till körbara filer, kommandorader och användarnamn sparas i fångstfilen. En kommandorad kan innehålla ett lösenord.',
359:'<html><head/><body><p>När fångsten har gått över till nästa fil och maxantalet filer har överskridits tas den äldsta filen bort.</p></body></html>',
362:'Alternativ',
363:'Visningsalternativ',
364:'<html><head/><body><p>Med det här alternativet visas de infångade paketen omedelbart på huvudskärmen. Observera: Det här gör fångsten långsammare och kan leda till fler tappade paket.</p></body></html>',
366:'<html><head/><body><p>Paketlistan rullar automatiskt till det senast fångade paketet när alternativet ”Uppdatera paketlistan i realtid” är aktiverat.</p></body></html>',
367:'Rulla automatiskt under fångst i realtid',
368:'<html><head/><body><p>Visa dialogrutan med fångstinformation medan fångsten pågår.</p></body></html>',
369:'Visa fångstinformation under fångst i realtid',
371:'Utför namnuppslagning på MAC-nivå medan paket fångas.',
373:'<html><head/><body><p>Utför namnuppslagning på nätverksnivå medan fångsten pågår.</p></body></html>',
375:'Utför namnuppslagning på transportnivå medan fångsten pågår.',
377:'Stoppa fångsten automatiskt efter…',
378:'<html><head/><body><p>Stoppa fångsten efter det angivna antalet paket.</p></body></html>',
379:'Stoppa fångsten efter det angivna antalet paket.',
380:'<html><head/><body><p>Stoppa fångsten efter att det angivna antalet filer har skapats.</p></body></html>',
381:'Stoppa fångsten efter att det angivna antalet filer har skapats.',
382:'<html><head/><body><p>Stoppa fångsten efter att den angivna datamängden har fångats.</p></body></html>',
383:'Stoppa fångsten efter att den angivna datamängden har fångats.',
384:'Stoppa fångsten när den angivna tiden har gått.',
385:'<html><head/><body><p>Ange vid behov en tillfällig katalog för fångstfiler utan namn.</p></body></html>',
389:'Registrera inte processinformation',
391:'Registrera process-ID:n, namn, sökvägar, kommandorader och användarnamn',
392:'Lämna fältet tomt för att använda en temporär fil',
394:'Ange en tillfällig katalog',
395:'Stöds inte på den här plattformen.',
397:'<html><head/><body><p>Registrera vilka processer på den här datorn som skickade eller tog emot varje paket från TCP- och UDP-nätverksuttag. Vilka processer som kan identifieras beror på vilka behörigheter du har, och paket från nätverksuttag som bara är öppna en mycket kort stund kan missas.</p></body></html>',
399:'Flera filer: den begärda filstorleken är för stor. Filen får inte vara större än 2 TB.',
400:'Flera filer: inget filnamn för fångstfilen har angetts. Du måste ange ett filnamn om du vill använda flera filer.',
}
review=[]
for row in rows:
 tid=row['translation_id'];before=row['target'];wanted=({'other':fixes[row['order']]} if row['order'] in fixes else None)
 if wanted:
  u=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);u.raise_for_status()
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if wanted and target!=wanted:raise RuntimeError(f'Readback mismatch {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0008-reviewed.json');out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
