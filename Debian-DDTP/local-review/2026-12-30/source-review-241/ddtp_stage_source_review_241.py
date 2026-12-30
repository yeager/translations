#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 241."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-241.json'
SOURCE_HASH='69aa5ce0f81807f511aa81c11ef41e482e49c4b28760efd5a335ff1b6d7d2a20'
REVIEW={'libgepub-0.7-0': ('bibliotek för läsning av EPUB-filer', ['libgepub är ett GObject-baserat bibliotek för hantering och rendering av EPUB-dokument.', 'Detta paket innehåller C-biblioteket.'], 'Bibliotekstyp, format och språk återges.'), 'liblzo2-dev': ('datakomprimeringsbibliotek (utvecklingsfiler)', ['LZO är ett portabelt bibliotek för förlustfri datakomprimering. Detta paket innehåller huvudfiler och statiska bibliotek för LZO:s datakomprimeringsbibliotek.'], 'Komprimeringstyp och utvecklingsfiler återges.'), 'libnanomsg5': ('högpresterande implementation av skalbarhetsbibliotek', ['nanomsg är ett uttagsbibliotek som tillhandahåller flera vanliga kommunikationsmönster. Målet är att göra nätverkslagret snabbt, skalbart och lättanvänt. Det är implementerat i C och fungerar på många operativsystem utan ytterligare beroenden.', 'Kommunikationsmönstren, som också kallas ”skalbarhetsprotokoll”, är grundläggande byggstenar för distribuerade system. Genom att kombinera dem kan du skapa en mängd distribuerade program. Följande skalbarhetsprotokoll är för närvarande tillgängliga:', 'PAIR – enkel en-till-en-kommunikation\nBUS – enkel många-till-många-kommunikation\nREQREP – gör det möjligt att bygga kluster av tillståndslösa tjänster som behandlar användarförfrågningar\nPUBSUB – distribuerar meddelanden till stora grupper av intresserade prenumeranter\nPIPELINE – samlar meddelanden från flera källor och lastbalanserar dem mellan många mål\nSURVEY – gör det möjligt att fråga efter tillståndet hos flera program på en gång'], 'Samtliga sex kommunikationsprotokoll och deras roller återges.'), 'libsisu-inject-java': ('behållare för beroendeinjektion för Java', ['Sisu är en modulär behållare baserad på JSR-330 med stöd för sökning i klassökvägen, automatisk bindning och dynamisk automatisk sammankoppling. Sisu använder Google-Guice för beroendeinjektion och grundläggande JSR-330-stöd, men tar bort behovet av att skriva uttryckliga bindningar i Guice-moduler.'], 'JSR-330, Guice och automatisk bindning återges.'), 'libspring-aop-java': ('modulärt Java/J2EE-ramverk för program – AOP', ['Spring är ett skiktat Java/J2EE-ramverk som ger Java-utvecklare stor frihet och samtidigt tillhandahåller väldokumenterade och lättanvända lösningar för vanliga branschbehov.', 'Detta paket tillhandahåller org.springframework.aop.jar och org.springframework.aspects.jar, ramverket för aspektorienterad programmering.'], 'JAR-filernas namn och AOP återges.'), 'linux-headers-7.3.9+deb14-amd64': ('Linux 7.3.9 för 64-bitars datorer (modulutveckling)', ['Detta paket tillhandahåller de arkitekturspecifika kärnhuvudfilerna för Linux-kärnan 7.3.9+deb14-amd64, som vanligen används för att bygga kärnmoduler utanför kärnträdet. Filerna installeras i /usr/src/linux-headers-7.3.9+deb14-amd64 och kan användas för att bygga moduler som laddas i kärnan från paketet linux-image-7.3.9+deb14-amd64.'], 'Kärnversion, arkitektur och sökväg återges.'), 'nkf': ('filter för konvertering av kanji-kodning i nätverk', ['Nkf är en konverterare av kanji-kodning för nätverk, värddatorer och terminaler. Det konverterar inkommande kanji-kod till angiven kanji-kodning, exempelvis 7-bitars JIS, MS-kanji (Shifted-JIS) eller EUC.'], 'Kodningarna och användningsområdet återges.'), 'passwordsafe': ('enkel och säker lösenordshantering', ['Password Safe gör det möjligt att enkelt skapa en skyddad och krypterad lista med användarnamn och lösenord. Med Password Safe behöver du bara skapa och komma ihåg ett enda ”huvudlösenord” som du själv väljer för att låsa upp och komma åt hela listan.', 'Detta är GNU/Linux-versionen av den populära lösenordshanteraren PasswordSafe, som ursprungligen utformades av säkerhetsteknikern Bruce Schneier och fick öppen källkod 2002.', 'Kompatibel med versionerna 1.x, 2.x och 3.x av databasformatet.'], 'Huvudlösenord, plattform och formatversioner återges.'), 'prometheus-hacluster-exporter': ('Prometheus-exportör för tjänster i HA-kluster', ['En Prometheus-exportör för tjänster i Pacemaker-kluster, skriven i Go.', 'Tjänsten hämtar status för Corosync-, Pacemaker-, SBD- och DRBD-tjänster och exporterar den via HTTP så att Prometheus kan använda den.'], 'Datakällor, språk och exportgränssnitt återges.'), 'python3-iterable-io': ('Python-bibliotek som anpassar itererbara objekt till ett filliknande gränssnitt', ['iterable-io är ett litet Python-bibliotek som tillhandahåller en adapter så att det går att läsa från itererbara objekt på samma sätt som från filobjekt.', 'Det är främst användbart för att koppla samman två inkompatibla gränssnitt. Ett exempel är när det ena gränssnittet förväntar sig ett filobjekt som det kan anropa .read() på och det andra bara tillhandahåller en generator av byte.'], 'Adapter, .read() och bytegeneratorn återges.'), 'python3-pyqt6.qtpositioning': ('Python-bindningar för positionsmodulen i Qt 6', ['Qt Positioning API tillhandahåller positionsinformation.', 'Detta paket innehåller modulen QtPositioning för PyQt6.'], 'API, modul och version återges.'), 'qimgv': ('Qt-bildvisare med valfritt videostöd', ['Qimgv är en snabb, anpassningsbar och lättanvänd bildvisare skriven i Qt. Den tillhandahåller också valfritt stöd för video.'], 'Verktygets egenskaper och videostöd återges.'), 'tcl-tls': ('TLS- och OpenSSL-tillägg till Tcl', ['Detta paket möjliggör kommunikation över SSL-krypterade kanaler i Tcl.', 'Både klient- och serversidans uttag är möjliga. Dessutom bör fullständig filevent-semantik vara bevarad.'], 'Krypterade kanaler och filevent-semantik återges.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
