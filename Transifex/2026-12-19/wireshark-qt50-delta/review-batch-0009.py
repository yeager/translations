import json,requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/'
rows=json.loads(Path(__file__).with_name('batch-0009-current.json').read_text())
fixes={
401:'Flera filer: ingen filgräns har angetts. Du måste ange en filstorlek, ett tidsintervall eller ett antal paket per fil.',
405:'<html><head/><body><p>Du bör troligen aktivera det här. Vanligtvis fångar ett nätverkskort bara trafik som skickas till den egna nätverksadressen. Markera det här alternativet om du vill fånga all trafik som nätverkskortet kan ”se”. Läs avsnittet med vanliga frågor för mer information om paketfångst i växlade nätverk.</p></body></html>',
407:'<html><head/><body><p>Vanligtvis fångar ett trådlöst nätverkskort bara trafik till och från sin egen nätverksadress och endast <em>användardata</em>trafik med ”falska” Ethernet-huvuden. Markera det här alternativet om du vill fånga all trafik som trådlösa nätverkskort kan ”se”, eller om du är intresserad av ramar för hantering eller styrning enligt 802.11 eller information från radiolagret. Övervakningsläget beror på det trådlösa nätverkskortet och dess drivrutin. Läs wikin för mer information om paketfångst i WLAN.</p></body></html>',
409:'<html><head/><body><p>Fånga paket i nästa generations fångstfilformat.</p></body></html>',
411:'Registrera information om processerna som paketen tillhör:',
412:'<html><head/><body><p>Välj vilken processinformation som ska registreras i pcapng-filer. Sökvägar till körbara filer, kommandorader och användarnamn kan innehålla känslig information; en kommandorad kan innehålla ett lösenord.</p></body></html>',
413:'<html><head/><body><p>Uppdatera paketlistan medan fångsten pågår. Det kan leda till tappade paket i nätverk med hög hastighet.</p></body></html>',
416:'<html><head/><body><p>Hur ofta fångsten meddelar det grafiska gränssnittet om nya paket. Det påverkar hur ofta gränssnittet uppdateras och tidtagarnas upplösning.</p></body></html>',
417:'<html><head/><body><p>Intervallet mellan uppdateringar av paketlistan. Det påverkar hur ofta gränssnittet uppdateras och tidtagarnas upplösning.</p></body></html>',
419:'<html><head/><body><p>Katalog där tillfälliga fångstfiler skrivs. Lämna fältet tomt om du vill använda systemets standardkatalog. Katalogen åsidosätts av kommandoradsflaggan --temp-dir.</p></body></html>',
420:'Bläddra…',
421:'Läs inte in gränssnitt vid programstart',
422:'Inaktivera externa fångstgränssnitt',
423:'<p>Lokala gränssnitt är inte tillgängliga eftersom ingen drivrutin för paketfångst är installerad.</p><p>Du kan åtgärda problemet genom att installera <a href="https://npcap.com/">Npcap</a>.</p>',
424:'Ingenting',
425:'Process-ID:n och processnamn',
426:'Process-ID:n, processnamn, sökvägar, kommandorader och användarnamn',
427:'Tillfällig katalog',
428:'Symbolen ”@” ignoreras.',
429:'Dialogruta',
431:'Lägg till en ny färgregel.',
432:'Duplicera den här färgregeln.',
433:'Rensa alla färgregler.',
434:'Ange förgrundsfärg för den här regeln.',
436:'Ange bakgrundsfärg för den här regeln.',
438:'Använd den här regeln som visningsfilter.',
439:'Använd som filter',
440:'Välj en fil och lägg till dess filter sist i listan.',
442:'Färgregler %1',
446:'Importera…',
447:'Exportera…',
448:'Kopiera färgregler från en annan profil.',
449:'Dubbelklicka för att redigera. Dra för att flytta. Reglerna behandlas i ordning tills en träff hittas.',
450:'Importera färgregler',
}
review=[]
for row in rows:
 tid=row['translation_id'];before=row['target'];wanted=({'other':fixes[row['order']]} if row['order'] in fixes else None)
 if wanted:
  u=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);u.raise_for_status()
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if wanted and target!=wanted:raise RuntimeError(f'Readback mismatch {row["order"]}: {target}')
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0009-reviewed.json');out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
