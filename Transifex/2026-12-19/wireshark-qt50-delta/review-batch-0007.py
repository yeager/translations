import json,requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
rows=json.loads(Path(__file__).with_name('batch-0007-current.json').read_text())
fixes={
302:'Flera filter är valda. Åsidosätt dem här eller lämna fältet tomt för att behålla dem.',
305:'Inga gränssnitt är valda',
307:'Det går inte att kontrollera fångstfiltret (BPF-tillägg kräver en aktiv paketfångst)',
310:'Stoppa fångsten',
314:'<html><head/><body><p>Du bör troligen aktivera det här. Vanligtvis fångar ett nätverkskort bara trafik som skickas till den egna nätverksadressen. Markera det här alternativet om du vill fånga all trafik som nätverkskortet kan ”se”. Läs FAQ:n för mer information om hur man fångar paket i ett växlat nätverk.</p></body></html>',
317:'Hantera gränssnitt…',
318:'Fångstfilter för valda gränssnitt:',
321:'<html><head/><body><p>Ange filnamnet där fångade data ska skrivas. Som standard används en temporär fil.</p></body></html>',
322:'Spara fångsten i en permanent fil',
324:'Bläddra…',
329:'<html><head/><body><p>I stället för en enda fångstfil skapas flera filer.</p><p>Filnamnen innehåller ett löpnummer och fångstens starttid.</p><p>OBS! Om detta är aktiverat MÅSTE minst ett kriterium för att skapa en ny fil vara valt.</p></body></html>',
330:'Skapa en ny fil automatiskt…',
332:'Byt till nästa fil när det angivna antalet paket har fångats.',
334:'Byt till nästa fil när filstorleken överskrider den angivna gränsen.',
338:'Byt till nästa fil när fångstens varaktighet i den aktuella filen överskrider den angivna tiden.',
343:'Byt till nästa fil när klockslaget är en jämn multipel av det angivna intervallet.\nExempel: ange 1 timme om du vill skapa en ny fil varje hel timme.',
344:'<html><head/><body><p>Vanligtvis fångar ett trådlöst nätverkskort bara trafik till och från sin egen nätverksadress och endast <em>användardatatrafik</em> med ”falska” Ethernet-huvuden. Markera det här alternativet om du vill fånga all trafik som trådlösa nätverkskort kan ”se”, eller om du är intresserad av hanterings- eller kontrollramar enligt 802.11 eller information från radiolagret. Övervakningsläget är beroende av det trådlösa nätverkskortet och dess drivrutin. Läs wikin för mer information om paketfångst i WLAN.</p></body></html>',
349:'Infixmönster för filnamn',
350:'<html><head/><body><p>I flerfilläge infogas datum, tid och filindex mellan filnamnsmallen och eventuell ändelse. Välj ordning.</p></body></html>',
}
review=[]
for row in rows:
 tid=row['translation_id'];before=row['target'];wanted=({'other':fixes[row['order']]} if row['order'] in fixes else None)
 if wanted:
  u=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);u.raise_for_status()
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if wanted and target!=wanted:raise RuntimeError(f'Readback mismatch {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0007-reviewed.json');out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
