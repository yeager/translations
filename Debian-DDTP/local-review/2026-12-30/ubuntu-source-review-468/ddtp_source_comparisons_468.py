"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'procinfo': ('Verktyg för att visa information från /proc och /sys',
  wrap('Paketet tillhandahåller tre små program som samlar systeminformation från olika filer under /proc och /sys och skriver ut den på skärmen:')+
  P+bullets(['lsdev: information från /proc om installerad maskinvara',
   'procinfo: statistik för systemövervakning från /proc och /sys',
   'socklist: sammanfattning av öppna nätverksuttag från /proc/net'],'*')),
 'python3-httpcore2': ('Minimalt HTTP-klientbibliotek på låg nivå för Python',
  wrap('HTTP Core gör bland annat följande:')+N+bullets([
   'Skickar HTTP-förfrågningar',
   'Tillhandahåller tråd- och trådsäker anslutningspoolning'.replace('tråd- och trådsäker','trådsäker och uppgiftssäker'),
   'Stöder HTTP(S)-proxy och SOCKS-proxy','Stöder HTTP/1.1 och HTTP/2',
   'Tillhandahåller både synkrona och asynkrona gränssnitt',
   'Stöder asyncio och trio som asynkrona bakändar'],'*')),
 'uget': ('Lättanvänd nedladdningshanterare skriven i GTK+',
  wrap('Uget (tidigare urlgfe) är en enkel, resurssnål och lättanvänd nedladdningshanterare. Det har följande funktioner:')+N+bullets([
   'Återuppta nedladdningar','Köa nedladdningar','Sortera nedladdningar i kategorier',
   'Integration med Mozilla Firefox via insticksmodulen Flashgot','Övervakning av urklippet',
   'Importera nedladdningar från HTML-filer','Massnedladdning'],'*')+
  P+wrap('Det kan också startas från kommandoraden.')),
 'node-call-bound': ('Robusta anropsbundna JavaScript-intrinsics med call-bind och get-intrinsic',
  wrap('node-call-bound tillhandahåller robusta anropsbundna JavaScript-intrinsics för användning i node-call-bind.')),
 'libtie-simple-perl': ('Enkelt sätt att binda Perl-variabler med tie',
  wrap('Paketet tillhandahåller Perl-modulen Tie::Simple. Modulen utökar funktionen tie så att man snabbt kan skapa nya typer av tie-objekt utan att skapa en fullständig Tie::Something-klass. Tanken är att förenkla för programmerare vid bindningar som bara används en gång, vilket ibland är användbart.')+
  P+wrap('Klassen Tie::Simple är egentligen ett gränssnitt till andra klasser som utför arbetet när bindningen har gjorts. Paketet försöker automatiskt avgöra vad du vill göra.')),
 'ruby-grpc': ('gRPC-system i Ruby',
  wrap('Skicka RPC-anrop från Ruby med gRPC. gRPC är ett snabbt och allmänt ramverk för fjärrproceduranrop med öppen källkod.')+
  P+wrap('Några funktioner i gRPC:')+N+bullets([
   'Enkla tjänstedefinitioner','Fungerar över språk- och plattformsgränser',
   'Snabb start och möjlighet att skala','Tvåvägsströmning och inbyggd autentisering'],'*')),
 'cantata': ('Qt-klient för musikspelardemonen (MPD)',
  wrap('Cantata är ett grafiskt gränssnitt för musikspelardemonen MPD. Det erbjuder många verktyg för att visa och hantera musiksamlingen, bland annat:')+
  P+bullets(['Bibliotek sorterat efter album, artist, spår eller katalog',
   'Album med omslagsbilder','Användardefinierade spellistor','Dynamiska spellistor',
   'Strömmar och internetradio','Sångtexter','Artistinformation från Wikipedia',
   'Stöd för enheter med USB-masslagring, MTP och cd-skivor'],'*')),
 'ddrescueview': ('Grafisk visare för GNU ddrescue-kartfiler',
  wrap('Det här lilla verktyget låter användaren granska ddrescues kartfiler i ett lättanvänt grafiskt gränssnitt. Huvudfönstret visar ett rutnät av block där varje blocks färg anger vilka blocktyper det innehåller. Många känner igen den här typen av vy från defragmenteringsprogram.')+
  P+wrap('Funktioner:')+N+bullets([
   'Visa ddrescue-kartan som färgade block',
   'Undersök varje block i bilden och se en detaljerad lista över kartposter som ingår i det',
   'Läs automatiskt om kartfilen för att följa räddningsprocessen',
   'Visa enheter med decimala (KB, MB med flera) eller binära (KiB, MiB med flera) prefix'],'*')),
}
_s,_l=REVIEW['node-call-bound']
REVIEW['node-call-bound']=('Robusta anropsbundna JavaScript-intrinsics med call-bind och get-intrinsic',_l)
_s,_l=REVIEW['ruby-grpc']
REVIEW['ruby-grpc']=('GRPC-system i Ruby',_l.replace('med gRPC.', 'med GRPC (gRPC).'))
_s,_l=REVIEW['ddrescueview']
REVIEW['ddrescueview']=(_s,_l.replace('grafiskt gränssnitt','grafiskt användargränssnitt (GUI)'))
_s,_l=REVIEW['node-call-bound']
REVIEW['node-call-bound']=('JavaScript-intrinsics med `call-bind` och `get-intrinsic`',_l)
_s,_l=REVIEW['ruby-grpc']
_a,_b=_l.split(P,1)
REVIEW['ruby-grpc']=(_s,wrap(' '.join(_a.split()))+P+_b)
_s,_l=REVIEW['ddrescueview']
_a,_b=_l.split(P,1)
REVIEW['ddrescueview']=(_s,wrap(' '.join(_a.split()))+P+_b)
