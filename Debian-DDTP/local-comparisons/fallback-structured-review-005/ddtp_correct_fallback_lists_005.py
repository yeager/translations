#!/usr/bin/env python3
"""Fifth bounded exact-source structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-003.json'
CORRECTIONS={
'libpdf-api2-perl':('modul för att skapa, ändra och granska PDF-filer',[
 'PDF::API2 började som ett lättanvänt API kring de Text::PDF-moduler som Martin Hosken skapade.',
 ('Funktioner:',[
  'Kan arbeta med flera öppna PDF-filer samtidigt','Erbjuder ett objektorienterat API','Stöder de 14 grundläggande PDF Core-teckensnitten','Stöder TrueType- och OpenType-teckensnitt med både TT- och CFF-konturer','Stöder Adobe Type 1-teckensnitt (pfb/pfa/afm)','Kan bädda in bitmappsbilder i formaten jpeg, ppm och png direkt','Kan ändra befintliga PDF-filer samt importera och klona sidor','Har en enklare version av API:et för nybörjare'],'-')]),
'libmbedtls-dev':('lättviktigt kryptografi- och SSL/TLS-bibliotek – utvecklingsfiler',[
 ('mbed TLS (tidigare PolarSSL) är ett resurssnålt kryptografibibliotek med öppen källkod som ger program stöd för SSL och TLS. Det har ett lättbegripligt API och dokumenterade headerfiler, så att koden går att förstå. Funktioner:',[
  'Symmetriska algoritmer som AES, Blowfish, Triple-DES, DES, ARC4, Camellia och XTEA','Hashalgoritmer som SHA-1, SHA-2, RIPEMD-160 och MD5','Entropipool och slumptalsgeneratorer som CTR-DRBG och HMAC-DRBG','Algoritmer med publika nycklar som RSA, elliptiska kurvor, Diffie-Hellman, ECDSA och ECDH','TLS 1.0, 1.1 och 1.2','Abstraktionslager för chiffer, hashfunktioner, operationer med publika nycklar, plattform och trådar'],'-'),
 'Det här paketet innehåller headerfiler och statiska bibliotek för mbed TLS.']),
'dosbox-x':('DOS-emulator med fullständig och noggrann maskinvaruemulering',[
 'DOSBox-X är en omfattande DOS-emulator som stöder DOS-program, däribland Windows 3.x och Windows 9x, och strävar efter noggrann maskinvaruemulering. Den bygger på den ursprungliga DOSBox och innehåller funktioner från flera avknoppningar, bland annat SVN Daum, ECE, DOSBox Staging, DOSVAX och vDosPlus.',
 ('Funktioner:',[
  'Inbyggd rullgardinsmeny','Grafiskt konfigurationsverktyg','Stöd för sparade tillstånd','Emulering av NEC PC-98, AX och J-3100','DOS/V-stöd för kinesiska, japanska och koreanska språk','Stöd för CONFIG.SYS-kommandon','Utskriftsstöd','Stöd för långa filnamn','Emulering av DOS SHARE','Stöd för möss med rullhjul, inklusive CuteMouse API för rullhjul','Emulering av 3Dfx Voodoo-kretsar','Emulering av NE2000','Emulering av MT-32'],'-'),
 'DOSBox-X är inte en direkt uppgradering av DOSBox, men DOSBox-användare bör kunna använda DOSBox-X utan svårighet.']),
'node-execa':('bättre `child_process`',[
 ('Den är bättre på följande sätt:',[
  'Har ett Promise-gränssnitt.','Tar bort EOF från utdata så att `stdout.trim()` inte behövs.','Stöder shebang-binärfiler på flera plattformar.','Har bättre stöd för Windows.','Har större maximal buffert: 10 MB i stället för 200 KB.','Kör lokalt installerade binärfiler med namn.','Städar upp startade underprocesser när huvudprocessen avslutas.'],'-'),
 'Node.js är en händelsestyrd JavaScript-motor på serversidan.']),
'baresip-core':('portabel och modulär SIP-användaragent – kärndelar',[
 'En modulär SIP-användaragent med stöd för ljud och video och många IETF-standarder, däribland SIP, SDP, RTP/RTCP, STUN, TURN, ICE och WebRTC.',
 ('Den stöder både IPv4 och IPv6 samt följande funktioner:',[
  'Ljudkodekar: AMR, aptX, EBU ACIP, G.711, G.722, G.726, GSM, L16, MPA och OPUS.','Videokodekar: H.263, H.264, H.265, MPEG4, VP8 och VP9.','Ljuddrivrutiner: Alsa, GStreamer, JACK, OSS, Portaudio, PulseAudio och sndio.','Videokällor: FFmpeg avformat, Video4Linux2 och X11 Grabber.','Videoutmatning: SDL2 och X11.','Passage genom NAT: STUN, TURN, ICE och NAT-PMP.','Kryptering av medier: SRTP och DTLS-SRTP.','Telemetrimeddelanden: MQTT.','Styrgränssnitt: JSON-over-TCP.']),
 'Några av funktionerna tillhandahålls i de separata paketen baresip-gtk, baresip-ffmpeg, baresip-gstreamer och baresip-x11.']),
'bashtop':('Resursövervakare som visar användning och statistik',[
 ('Resursövervakare som visar användning och statistik för processor, minne, diskar, nätverk och processer. bashtop har:',[
  'Ett lättanvänt, spelinspirerat menysystem.','Ett snabbt och responsivt gränssnitt där processer väljs med UP- och DOWN-tangenterna.','Detaljerad statistik för vald process.','Möjlighet att filtrera processer.','Enkelt byte mellan sorteringsalternativ.','Möjlighet att skicka SIGTERM, SIGKILL och SIGINT till vald process.','En meny för att ändra alla alternativ i inställningsfilen.','Automatiskt skalad graf över nätverksanvändning.','Visning av aktuella läs- och skrivhastigheter för diskar.','Flera valbara metoder för datainsamling när det körs på Linux.'],'-')]),
'gwyddion':('Verktyg för visualisering och analys av svepspetsmikroskopi',[
 ('Gwyddion är ett modulärt program för visualisering och analys av data från svepspetsmikroskopi (SPM). Det är främst avsett för analys av höjdfältsdata från mikroskopitekniker som:',[
  'Atomic Force Microscopy (AFM),','Magnetic Force Microscopy (MFM),','Scanning Tunneling Microscopy (STM),','Near-field Scanning Optical Microscopy (SNOM eller NSOM)']),
 'Det här paketet innehåller huvudprogrammet och dess moduler. Det innehåller också en miniatyrbildsgenerator för GNOME och Xfce som skapar förhandsvisningar av alla filtyper som Gwyddion känner igen.']),
'libjing-java':('RELAX NG-validerare – bibliotek',[
 ('Det här tillhandahåller en validerare för:',[
  'RELAX NG 1.0-specifikationen,','RELAX NG Compact Syntax och','delar av RELAX NG DTD Compatibility, särskilt kontroll av ID/IDREF/IDREFS.'],'-'),
 'Det här paketet innehåller Java-biblioteket']),
'python3-qwt':('Qwt-implementation i ren Python 3',[
 'Paketet qwt är en implementation av C++-biblioteket Qwt helt i Python, med följande begränsningar.',
 ('Följande `Qwt`-klasser implementeras inte på nytt i `qwt`, eftersom de viktigaste funktionerna redan finns i `guiqwt`:',[
  'QwtPlotZoomer','QwtCounter','QwtEventPattern','QwtPicker','QwtPlotPicker']),
 'QwtClipper är ännu inte implementerad, och det blir troligen mycket svårt eller omöjligt att implementera den i ren Python utan prestandaproblem. Därför ritas hela kurvan fortfarande vid inzoomning i ett diagram. Vid stora datamängder ger inzoomning alltså ingen prestandavinst.',
 'Det här är Python 3-versionen av paketet.']),
'node-cosmiconfig':('Hitta och läs in konfiguration från olika platser',[
 ('Hitta och läs in ett konfigurationsobjekt från:',[
  'en egenskap i `package.json` (var som helst uppåt i katalogträdet)','en JSON- eller YAML-baserad rc-fil (var som helst uppåt i katalogträdet)','en CommonJS-modul i `.config.js` (var som helst uppåt i katalogträdet)'],'-'),
 'Node.js är en händelsestyrd JavaScript-motor på serversidan.']),
}
GWYDDION_TAIL='och andra. Det kan dock också användas för analys av godtyckliga höjdfält och bilder.'

def build():
 source={r['package']:r for r in json.loads(SOURCE.read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  if name=='gwyddion':parts[0]+='\n'+para(GWYDDION_TAIL)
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
 out=ROOT/'DDTP-fallback-structured-reviewed-005-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
