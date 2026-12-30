#!/usr/bin/env python3
"""Stage source-compared Swedish descriptions from snapshot 414."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'tsocks': ('Transparent nätverksåtkomst via en SOCKS 4- eller 5-proxy', [
'Tsocks tillhandahåller transparent nätverksåtkomst via en SOCKS-proxy av version 4 eller 5 (vanligen på en brandvägg). Tsocks fångar upp de anrop som program gör för att upprätta TCP-anslutningar och förmedlar dem via proxyn vid behov. Detta gör att befintliga program kan använda SOCKS utan omkompilering eller ändringar.']),
'natpmpc': ('Portabel, fullständigt kompatibel NAT-PMP-implementation (klient)', [
'NAT-PMP är en direkt konkurrent till UPnP IGD-specifikationen. Det ger ett sätt att passera NAT. Det ingår i Bonjour-protokollspecifikationerna och stöds för närvarande främst av Apples programvara och maskinvara. För att lägga till NAT-PMP-stöd i din *BSD-, Linux- eller (Open)Solaris-router kan du titta på MiniUPnPd, som stöder NAT-PMP utöver UPnP sedan december 2007!',
'libnatpmp är ett försök att skapa en portabel och fullständigt kompatibel klientimplementation av protokollet NAT-PMP. Det bygger på icke-blockerande uttag och alla API-anrop är asynkrona. Därför är det mycket enkelt att integrera NAT-PMP-koden i händelsestyrd kod.',
'Detta paket innehåller testklienten natpmpc.']),
'node-assert-plus': ('Litet skal över Node.js assert-modul med två extra funktioner', [
'Detta bibliotek är ett mycket litet skal över Nodes assert-modul med två funktioner: (1) möjligheten att inaktivera assertioner med miljövariabeln NODE_NDEBUG och (2) vissa API-skal för test av argument, till exempel assert.string(myArg, \'myArg\').',
'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
'node-sync-content': ('Synkronisering mellan kataloger i ren JavaScript', [
'Detta paket gör det möjligt att synkronisera filer mellan två kataloger fil för fil, endast när innehållet skiljer sig åt.',
'Detta är ett beroende till tshy, ett verktyg för att bygga TypeScript-paket för Node.',
'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
'node-url-parse': ('Tolkar URL:er i Node med URL-modulen och i webbläsaren med DOM', [
'Metoden url-parse exponerar två olika API-gränssnitt. Dels gränssnittet url som du känner igen från Node.js, dels det nya URL-gränssnittet som finns i de senaste webbläsarna.',
'Sedan version 0.1 har vi gått från att använda DOM:s <a>-element för URL-tolkning till en lösning helt baserad på reguljära uttryck. Huvudskälet är att göra URL-tolken tillgänglig i olika JavaScript-miljöer där DOM inte alltid är åtkomlig, som i Worker-miljöer. Modulen har fortfarande ett mycket litet utrymmesbehov eftersom den främst är avsedd att paketeras med klientkod. Problemet med en lösning baserad på reguljära uttryck är att den krävde många uppslagningar som orsakade stora problem i Firefox. Den senaste och nuvarande lösningen är därför ren strängtolkning som delar upp URL:en i mindre delar.',
'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
'nss-tlsd': ('Demontjänst för krypterad DNS-namnuppslagning', [
'nss-tls är ett alternativt bibliotek för krypterad namnuppslagning med glibc som använder DNS-over-HTTPS (DoH).',
'glibcs namnuppslagare kan konfigureras via nsswitch.conf(5) för att använda nss-tls i stället för DNS-uppslagaren, eller falla tillbaka på DNS när nss-tls misslyckas.',
'På så sätt övergår alla program som använder standard-API:et för namnuppslagning (getaddrinfo(), gethostbyname() med flera) transparent från DNS till krypterad namnuppslagning, utan programändringar och med minimal resursförbrukning. nss-tls hanterar dock inte program som använder en egen inbyggd DNS-uppslagare.',
'Detta paket innehåller demonen som används tillsammans med NSS-modulen libnss-tls. Demonen körs i bakgrunden, tar emot namnuppslagningsförfrågningar via ett Unix-uttag och svarar med uppslagna adresser.']),
'python3-cwl-utils': ('Python-verktyg och automatiskt genererade klasser för CWL v1.0–v1.2', [
'De automatiskt genererade klasserna kan skapa, läsa in och spara objekt baserade på CWL (Common Workflow Language, öppna standarder för körbara beskrivningar av kommandoradsverktyg och arbetsflöden byggda av dem).',
'Se paketet cwl-utils för kommandoradsverktyg som använder dessa klasser.']),
'python3-mdit-py-plugins': ('Samling insticksmoduler för markdown-it-py', [
'Detta paket innehåller en samling centrala insticksmoduler som används i markdown-it-py.']),
'python3-pyogrio': ('Vektoriserad in- och utmatning av rumsliga vektorfilformat med GDAL/OGR', [
'Pyogrio tillhandahåller ett GeoPandas-inriktat API för OGR:s vektordatakällor, såsom ESRI Shapefile, GeoPackage och GeoJSON. Vektordatakällor har geometrier, exempelvis punkter, linjer eller polygoner, och associerade tabellfält med data.',
'Pyogrio använder en vektoriserad metod för att läsa och skriva GeoDataFrames till och från OGR:s vektordatakällor för snabbare samverkan. Det använder förkompilerade bindningar för GDAL/OGR så att prestandan främst begränsas av de underliggande datakälledrivarnas in- och utmatningshastighet snarare än flera steg av konvertering mellan Python- och GDAL/OGR-datatyper.',
'Du kan läsa dessa datakällor till GeoDataFrames, läsa enbart kolumner utan geometri till Pandas DataFrames eller till och med läsa icke-rumsliga datakällor som finns bredvid vektordatakällor, såsom tabeller i en ESRI File Geodatabase eller äldre DBF-filer.',
'Pyogrio gör det också möjligt att skriva GeoDataFrames till åtminstone några olika OGR-vektordatakällformat.']),
'python3-smart-open': ('Verktyg för strömning av stora filer', [
'smart-open är ett bibliotek för effektiv strömning av mycket stora filer till och från lagring som HDFS, WebHDFS, HTTP, HTTPS, SFTP eller det lokala filsystemet. Det stöder transparent komprimering och dekomprimering under körning för olika format (gzip, bz2 med flera).',
'Detta paket saknar stöd för S3 och GCS.']),
'ruby-coderay': ('Ruby-bibliotek för syntaxmarkering', [
'CodeRay är ett Ruby-bibliotek som kan läsa in en fil eller kodsträng och omvandla den till syntaxmarkerad HTML-utmatning.',
'CodeRay stöder många inmatningsspråk, däribland C, C++, CSS, Delphi, diff, Groovy, HTML, RHTML (Erb+HTML), Nitro-XHTML, Java, JavaScript, JSON, PHP, Python, Ruby, SQL och YAML.',
'CodeRay kan mata ut till HTML, JSON, XML och Yaml.']),
'zfsnap': ('Automatisk skapning och borttagning av ögonblicksbilder för ZFS', [
'zfSnap är ett enkelt sh-skript som skapar löpande ZFS-ögonblicksbilder med cron. Den främsta fördelen är att zfSnap är skrivet till 100% i /bin/sh och inte kräver någon ytterligare programvara.',
'zfSnap lagrar all information om en ögonblicksbild i dess namn.',
'Namn på ZFS-ögonblicksbilder har formatet Timestamp--TimeToLive.',
'Timestamp innehåller datum och tid då ögonblicksbilden skapades och TimeToLive (TTL) är den tid som ögonblicksbilden ska finnas kvar innan den är redo att tas bort.']),
'syncthing-relaysrv': ('Decentraliserad filsynkronisering – reläserver', [
'Syncthing är ett program som låter dig synkronisera filer mellan flera enheter. Det innebär att ändringar och skapande av filer på en dator automatiskt kopieras till dina andra datorer. Syncthing laddar inte upp dina data till molnet utan utbyter data mellan dina datorer så snart de är anslutna samtidigt.',
'Syncthing förlitar sig på ett nätverk av reläservrar som tillhandahålls av användargemenskapen. Vem som helst kan köra en sådan server, som då automatiskt ansluter till reläpoolen och blir tillgänglig för Syncthing-användare.',
'Detta paket innehåller reläserverns binärfil strelaysrv.']),
'task-spooler': ('Personlig schemaläggare för jobb', [
'Task spooler är ett Unix-system för satsvis körning där köade uppgifter körs efter varandra. Varje användare på varje system har en egen jobbkörningskö. Uppgifterna körs i rätt sammanhang, det vill säga det där de köades, från valfritt skal eller valfri process, och deras utdata och resultat kan enkelt följas. Det är mycket användbart när du vet att dina kommandon kräver mycket RAM, använder mycket diskutrymme, ger stora mängder utdata eller av någon annan anledning helst inte bör köras samtidigt.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-source-review-414.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Assistant source comparison of Swedish prose and technical identifiers.',compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
