#!/usr/bin/env python3
"""Stage Debian-source comparisons of Ubuntu suggestions, batch 416."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={
'libpcap0.8t64': ('Systemgränssnitt för paketfångst på användarnivå',[
'libpcap (Packet CAPture) tillhandahåller ett portabelt ramverk för nätverksövervakning på låg nivå. Användningsområdena omfattar insamling av nätverksstatistik, säkerhetsövervakning och nätverksfelsökning.',
'Eftersom nästan alla systemleverantörer tillhandahåller olika gränssnitt för paketfångst och flera verktyg behöver denna funktion skapade libpcap-författarna detta systemoberoende API för att underlätta portning och minska behovet av flera systemberoende moduler för paketfångst i varje program.']),
'libxfce4panel-2.0-4': ('Xfce4-panelbibliotek (GTK3-variant)',[
'Detta paket innehåller GTK3-varianten av panelbiblioteket, som används av olika insticksmoduler för Xfce-panelen.']),
'open-iscsi': ('iSCSI-initieringsverktyg',[
'Open-iSCSI-projektet är en högpresterande, transportoberoende implementation av iSCSI enligt RFC3720 för flera plattformar.',
'Open-iSCSI är uppdelat i användar- och kärndelar.',
'Kärndelen av Open-iSCSI är kod som skrivits från grunden och licensierats under GPL. Den implementerar iSCSI-datavägen (iSCSI Read och iSCSI Write) och består av tre laddningsbara moduler, scsi_transport_iscsi.ko, libiscsi.ko och iscsi_tcp.ko.',
'Användarutrymmet innehåller hela kontrollplanet, däribland konfigurationshanteraren, iSCSI Discovery, inloggnings- och utloggningshantering, felhantering på anslutningsnivå samt hantering av Nop-In och Nop-Out och i framtiden även textbearbetning, iSNS, SLP, Radius med mera.',
'Open-iSCSI i användarutrymmet består av en demonprocess som heter iscsid och ett administrationsverktyg som heter iscsiadm.',
'Detta paket innehåller demonen iscsid och administrationsverktyget iscsiadm.']),
'ruby-webrick': ('Verktygssats för HTTP-servrar i Ruby',[
'WEBrick är en verktygssats för HTTP-servrar som kan konfigureras som HTTPS-server, proxyserver och server för virtuella värdar.',
'Den ingick tidigare i Rubytolkens standardbibliotek och har sedan ruby3.0 endast funnits som en fristående gem.']),
'libgarcon-gtk3-1-0': ('Menybibliotek för Xfce (GTK3-bibliotek)',[
'garcon är en menyimplementation som följer Desktop Menu Specification från freedesktop.org.',
'Detta paket innehåller stödbiblioteket för GTK-3.']),
'ruby-ruby2-keywords': ('Bibliotek för källkodskompatibilitet mellan ruby2.7 och ruby3',[
'Detta paket tillhandahåller en tom metod, `Module#ruby2_keywords`, för ruby2.7 som används för att uppnå kompatibilitet på källkodsnivå mellan ruby2.7 och ruby3. På ruby3 gör den ingenting.']),
'python3-debianbts': ('Python-gränssnitt till Debians felrapporteringssystem',[
'Detta paket tillhandahåller modulen debianbts, som gör det möjligt att ställa frågor till Debians BTS via dess SOAP-gränssnitt och returnerar svaret i Pythons egna datatyper.']),
'gnome-themes-extra-data': ('Adwaita GTK 2-tema och Adwaita-dark GTK 3-tema – gemensamma filer',[
'Detta paket innehåller de gemensamma arkitekturoberoende filerna för Adwaita, det vanliga GNOME-temat, för verktygslådan GTK 2. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.',
'Detta paket gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat Adwaita-dark-tema. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att tillhandahålla både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOME:s inställningsprogram (gnome-control-center).']),
'libkf6baloowidgets6': ('Komponenter för användning med Baloo',[
'Baloo är ett ramverk för sökning och hantering av metadata.',
'Detta paket innehåller grafiska komponenter (GUI) för Baloo.']),
'python3-cycler': ('Sammansättningsbar iterator för nyckelordsargument (Python 3)',[
'När man använder matplotlib och ritar flera linjer vill man ofta växla mellan en eller flera Artist-stilar, men ritlogiken kan snabbt bli mycket komplicerad.',
'För att lösa detta och göra det enkelt att växla mellan godtyckliga kwargs utvecklades klassen `Cycler`, en sammansättningsbar iterator för nyckelordsargument.',
'Detta paket innehåller Python 3-versionen av Cycler.']),
'python3-webencodings': ('Python-implementation av WHATWG:s kodningsstandard',[
'För att vara kompatibla med äldre webbinnehåll vid tolkning av exempelvis Content-Type: text/html; charset=latin1 måste verktyg använda en viss uppsättning alias för kodningsetiketter och vissa överordnade regler. Till exempel är US-ASCII och iso-8859-1 på webben egentligen alias för windows-1252, och en UTF-8- eller UTF-16-BOM har företräde framför andra kodningsdeklarationer. Kodningsstandarden definierar alla sådana detaljer så att implementationer inte behöver försöka härleda varandras beteende.',
'Denna modul innehåller kodningsetiketter och identifiering av BOM, men själva implementationen av kodare och avkodare kommer från Python.',
'Detta paket tillhandahåller modulen för Python 3.']),
'liblwp-mediatypes-perl': ('Modul för att avgöra medietyp för en fil eller en URL',[
'LWP::MediaTypes tillhandahåller funktioner för att hantera medietyper (även kallade MIME-typer) och kodningar. Mappningen från filändelser till medietyper definieras av filen media.types. Om filen ~/.media.types finns används den i stället. För bakåtkompatibilitet letar modulen också efter ~/.mime.types.']),
'libjs-jquery-timepicker': ('Tillägg med tidsväljare för jQuery UI:s datumväljare',[
'Webbsidor som enbart använder jQuery UI:s datumväljare kan välja tidsstämplar med en upplösning på 1 dag. Med denna tidsväljare kan användaren ange tidsstämplar med en upplösning på 1 minut.']),
'libwebsockets19t64': ('Lättviktigt C-bibliotek för WebSockets',[
'Libwebsockets är ett lättviktigt bibliotek helt skrivet i C för både WebSockets-klienter och -servrar. Det har utformats för att använda minimalt med CPU- och minnesresurser och ge snabb genomströmning i båda riktningarna.',
'Detta paket innehåller det huvudsakliga delade biblioteket.']),
'torsocks': ('Använd SOCKS-kompatibla program med Tor',[
'Torsocks låter dig omdirigera nätverkstrafik från enskilda SOCKS-kompatibla program genom Tor-nätverket. Det ser också till att DNS-frågor hanteras korrekt och blockerar uttryckligen all UDP-trafik från programmet i fråga. Ett visst program kan läcka användar- eller systemdata på en nivå som varken Tor eller torsocks kan kontrollera. Det går därför inte att garantera till 100% att program är säkra att använda med Tor.']),
'ed': ('Klassisk UNIX-radredigerare',[
'ed är en radbaserad textredigerare. Den används för att skapa, visa, ändra och på andra sätt bearbeta textfiler.',
'red är en begränsad ed som endast kan redigera filer i den aktuella katalogen och inte kan köra skalkommandon.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-416.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected terminology and grammar.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
