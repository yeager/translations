#!/usr/bin/env python3
"""Sixth bounded source-grounded structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-004.json'
CORRECTIONS={
'kid3-cli':('Kommandoradsverktyg för redigering av ljudtaggar',[
 ('Med Kid3, en redigerare för ljudtaggar, kan du:',[
  'Redigera ID3v1.1-taggar i MP3-filer','Redigera alla ID3v2.3- och ID3v2.4-ramar i MP3-filer','Konvertera mellan ID3v1.1-, ID3v2.3- och ID3v2.4-taggar','Redigera taggar i MP3-, Ogg/Vorbis-, Opus-, DSF-, FLAC-, MPC-, APE-, MP4/AAC-, MP2-, Speex-, TrueAudio-, WavPack-, WMA-, WAV- och AIFF-filer samt i trackermoduler','Redigera taggar i flera filer samtidigt, till exempel artist, album, år och genre för alla filer i ett album','Skapa taggar från filnamn','Skapa taggar från innehållet i taggfält','Skapa filnamn från taggar','Skapa spellistefiler','Automatiskt ändra skiftläge och översätta strängar','Importera och exportera albumdata','Importera från gnudb.org, MusicBrainz, Discogs och Amazon']),
 'Det här paketet innehåller Kid3:s kommandoradsgränssnitt. För ett grafiskt gränssnitt (GUI) kan du använda kid3-qt eller kid3.']),
'emscripten':('Kompilator från LLVM till JavaScript',[
 'Emscripten är en kompilator från LLVM till JavaScript. Den tar LLVM-bitkod, även kallad LLVM IR, som kan genereras från C/C++ med Clang eller från andra språk som kan konverteras till LLVM-bitkod. Den kompilerar bitkoden till JavaScript som kan köras på webben eller var som helst där JavaScript kan köras.',
 ('Med Emscripten kan du:',[
  'Kompilera C- och C++-kod till JavaScript och köra den på webben','Köra kod även i språk som Python genom att kompilera CPython från C till JavaScript och tolka Python-kod där på webben']),
 ('Vissa användningar av Emscripten kräver ytterligare paket:',[
  'WASM2C kräver wabt (minst version 1.0.24-2).','emcmake kräver cmake.','emconfigure kan kräva automake.','emmake kräver make.','Alternativet --android för emrun kräver adb.','emscons kräver scons.','WebIDL Binder kräver python3-ply.'])]),
'libsecp256k1-6':('bibliotek för EC-operationer på kurvan secp256k1',[
 'Ett optimerat C-bibliotek för EC-operationer på kurvan secp256k1.',
 'Observera: Biblioteket är avsett att vara det bästa allmänt tillgängliga biblioteket för kryptografi på secp256k1-kurvan. Utvecklingen har dock främst inriktats på användning i Bitcoin-systemet. Annan användning kan vara mindre väl testad eller verifierad, och gränssnittet för den kan vara mindre genomtänkt. Korrekt användning kräver omsorg och en bedömning av om biblioteket passar programmets syfte.',
 ('Funktioner:',[
  'ECDSA-signering, verifiering och nyckelgenerering för secp256k1.','Additiva och multiplikativa justeringar av hemliga och publika nycklar.','Serialisering och parsning av hemliga nycklar, publika nycklar och signaturer.','Signering och generering av publika nycklar med konstant tidsåtgång och konstant åtkomstmönster till minnet.','Deterministisk ECDSA via RFC6979 eller en funktion som anroparen tillhandahåller.','Mycket effektiv implementation.','Lämpligt för inbyggda system.','Valfri modul för återställning av publika nycklar.','Valfri modul för ECDH-nyckelutbyte.'])]),
'tea':('grafisk textredigerare med syntaxmarkering',[
 'TEA ger dig hundratals funktioner. Vill du ha lite te?',
 ('TEA har:',[
  'Qt-baserat grafiskt gränssnitt (GUI) med flikar;','anpassningsbara kortkommandon;','stavningskontroll med aspell eller hunspell;','stöd för flera teckenkodningar;','syntaxmarkering;','stöd för kodutdrag och mallar;','funktioner för stränghantering, till exempel sortering, omvänd ordning, borttagning av formatering, trimning, filtrering och konvertering;','redigeringsstöd för Wikipedia, DocBook, LaTeX och Lout;','lässtöd för textbaserade ordbehandlingsformat (ABW, DOCX, FB2, KWD, ODT, RTF, SLA, SWX);','lässtöd för PDF- och DjVu-filer om de innehåller text;','bokmärken;','olika verktyg för XML/XHTML/HTML;','funktionen ”öppna vid markören” för href- och img-taggar i HTML;','förhandsvisning i externa webbläsare;','dra och släpp av textfiler och bilder;','inbyggd bildvisare för BMP, GIF, JPEG, PNG, SVG och WBMP.'])]),
'node-accepts':('innehållsförhandling på högre nivå för Node.js',[
 'Innehållsförhandling på högre nivå baserad på negotiator.',
 ('Utöver negotiator erbjuder den följande:',[
  'Typer kan anges som en array eller en argumentlista, till exempel `([\'text/html\', \'application/json\'])` respektive `(\'text/html\', \'application/json\')`.','Förkortningar för typer, till exempel `json`, kan användas.','Returnerar `false` när ingen typ matchar.','Behandlar saknade headerfält som `*`'],'-'),
 'Node.js är en händelsestyrd JavaScript-motor på serversidan.']),
'x2gothinclient-usbmount':('montering av USB-masslagring på klientsidan',[
 ('X2Go är en serverbaserad datormiljö med:',[
  'återupptagning av sessioner','stöd för låg bandbredd','sessionsförmedling','montering av masslagring på klientsidan','utskrifter på klientsidan','ljudstöd','autentisering med smartkort och USB-minne'],'-'),
 'x2gothinclient-usbmount:',
 'VIKTIGT: Använd det här paketet endast i X2Go Thin Client Environment. Det är avsett att installeras i en CHROOT-miljö',
 'Paketet lägger till montering av USB-masslagringsenheter på klientsidan med UDEV-regler i X2Go Thin Client.']),
'drumstick-tools':('Qt6/C++-omslag för ALSA Sequencer (verktyg)',[
 'Biblioteket är ett C++-omslag kring ALSA-bibliotekets sekvenserargränssnitt och använder Qt6-objekt, idiom och stil. ALSA Sequencer ger programvarustöd för MIDI-teknik på Linux. Kompletterande klasser för behandling av RMI- och WRK-filer ingår också.',
 ('Paketet innehåller följande verktyg från biblioteket:',[
  'drumstick-drumgrid: enkel trumsekvenserare i Qt.','drumstick-dumpmid: skriver ALSA MIDI-händelser till STDOUT.','drumstick-dumprmi: skriver MIDI-händelser från en RIFF MIDI-fil till STDOUT.','drumstick-dumpsmf: skriver MIDI-händelser från en MIDI-fil till STDOUT.','drumstick-dumpwrk: skriver MIDI-händelser från en Cakewalk WRK-fil till STDOUT.','drumstick-guiplayer: enkel spelare för MIDI-filer i Qt.','drumstick-metronome: MIDI-metronom utan grafiskt gränssnitt.','drumstick-playsmf: spelare för MIDI-filer utan grafiskt gränssnitt.','drumstick-sysinfo: visar information om ALSA MIDI.','drumstick-vpiano: GUI-program med ett virtuellt pianoklaviatur.'],'-')]),
'libzim9a':('biblioteksimplementation av ZIM-specifikationen',[
 'ZIM (Zeno IMproved) är ett öppet filformat för att lagra innehåll från wikier för användning utan nätanslutning. Formatet är främst inriktat på innehåll från Wikipedia och Wikimedia-projekt för sådan användning.',
 'libzim är standardimplementationen av ZIM-specifikationen och har metoder för att läsa och skriva ZIM-filer.',
 'ZIM är ett filformat utformat med fokus på att hämta ut och koda data från MediaWiki för användning utan nätanslutning.',
 ('Libzim har följande egenskaper:',[
  'Implementerat direkt i C++','Mycket snabbt','Litet minnes- och lagringsbehov','Få beroenden','Portabelt till de flesta operativsystem (Windows, Linux och Mac OS X)'])]),
'python3-gunicorn-h1c':('Snabb HTTP/1.1-tolk för Gunicorn med picohttpparser (Python 3)',[
 'Snabb HTTP/1.1-tolk för Gunicorn som använder picohttpparser.',
 ('Funktioner:',[
  'SIMD-optimerad parsning (SSE4.2 på x86, NEON på ARM)','Parsning av förfrågningar utan kopiering, med sen skapning av Python-objekt','Återanropsbaserad parser för integrering med asyncio (H1CProtocol)','Extrahering av vanliga headerfält (Content-Length, Transfer-Encoding, Connection)','Stöd för inkrementell parsning','Stöd för kodning av uppdelad överföring (chunked)','Generering av WSGI-miljöer och ASGI-scope','Tillämpning av samma begränsningar som Gunicorns Python-parser','Särskilda undantagstyper för valideringsfel']),
 'Paketet innehåller Python 3-versionen av biblioteket.']),
'python3-zake':('testverktyg för kazoo-biblioteket – Python 3.x',[
 'Zake är ett Python-paket med en uppsättning testverktyg för kazoo-biblioteket.',
 ('Det innehåller följande funktioner:',[
  'Åtkomst till lagring för att se vad som sparats eller skapats.','Ett klient-API som till största delen är kompatibelt med Kazoo.','Kommandon för synkronisering, transaktioner, skapande, hämtning och borttagning med mera.','Stöd för lyssnare.','Och mer …']),
 'Det förenklar tester genom en klient med ett API som liknar kazoo-klientens. Då behöver tester, program och bibliotek som använder kazoo inte en verklig ZooKeeper-server, som kanske saknas i testmiljön.',
 'Paketet innehåller modulen för Python 3.x.']),
}

def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-006-v2.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
