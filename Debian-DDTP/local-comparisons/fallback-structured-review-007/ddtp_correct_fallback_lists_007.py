#!/usr/bin/env python3
"""Seventh bounded exact-source structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-005.json'
DPF_NAMES=['glBars','Kars','Mini-Series (3BandEQ, 3BandSplitter, PingPongPan)',
 'ndc-Plugs (Amplitude Imposer, Cycle Shifter, Soul Force)','MVerb','Nekobi','ProM']
CRYPTO_CIPHERS='AES, DES, 3DES, CAST5, Blowfish, Twofish, Camellia, RC4, Salsa, XSalsa och ChaCha'
CRYPTO_HASH='SHA1, SHA2, SHA3, SHAKE, MD2, MD4, MD5, Keccak, Skein, Ripemd, Tiger, Whirlpool och Blake2'
CRYPTO_ASYM='DSA, RSA, DH, ECDH, ECDSA, ECC, Curve25519, Curve448, Ed25519 och Ed448'
CORRECTIONS={
'jing':('RELAX NG-validerare',[
 ('Det här tillhandahåller en validerare för:',[
  'RELAX NG 1.0-specifikationen,','RELAX NG Compact Syntax och','delar av RELAX NG DTD Compatibility, särskilt kontroll av ID/IDREF/IDREFS.'],'-')]),
'baresip-gtk':('portabel och modulär SIP-användaragent – GTK+-gränssnitt',[
 'En modulär SIP-användaragent med stöd för ljud och video och många IETF-standarder, däribland SIP, SDP, RTP/RTCP, STUN, TURN, ICE och WebRTC.',
 ('Den stöder både IPv4 och IPv6 samt följande funktioner:',[
  'Ljudkodekar: AMR, aptX, EBU ACIP, G.711, G.722, G.726, GSM, L16, MPA och OPUS.','Videokodekar: H.263, H.264, H.265, MPEG4, VP8 och VP9.','Ljuddrivrutiner: Alsa, GStreamer, JACK, OSS, Portaudio, PulseAudio och sndio.','Videokällor: FFmpeg avformat, Video4Linux2 och X11 Grabber.','Videoutmatning: SDL2 och X11.','Passage genom NAT: STUN, TURN, ICE och NAT-PMP.','Kryptering av medier: SRTP och DTLS-SRTP.','Telemetrimeddelanden: MQTT.','Styrgränssnitt: JSON-over-TCP.']),
 'Det här paketet tillhandahåller ett GTK+-gränssnitt för baresip.']),
'libghc-crypton-dev':('kryptografiska primitiver för Haskell',[
 ('En samling kryptografiska primitiver:',[
  'Symmetriska chiffer: '+CRYPTO_CIPHERS,
  'Hashfunktioner: '+CRYPTO_HASH,
  'MAC: HMAC, KMAC och Poly1305',
  'Asymmetrisk kryptografi: '+CRYPTO_ASYM,
  'Nyckelhärledningsfunktioner: PBKDF2, Scrypt, HKDF, Argon2, BCrypt och BCryptPBKDF',
  'Kryptografisk slumptalsgenerering: systementropi och deterministisk slumptalsgenerator',
  'Datarelaterat: Anti-Forensic Information Splitter (AFIS)'],'-'),
 'Paketet strävar efter att tillhandahålla en mycket omfattande uppsättning kryptografiska funktioner för alla.',
 'Paketet tillhandahåller ett bibliotek för programmeringsspråket Haskell. Mer information om Haskell finns på http://www.haskell.org/.']),
'python3-x2go':('Python-modul med X2Go-klient-API (Python 3)',[
 ('X2Go är en serverbaserad datormiljö med:',[
  'återupptagning av sessioner','stöd för låg bandbredd','sessionsförmedling','montering av masslagring på klientsidan','utskrifter på klientsidan','ljudstöd','autentisering med smartkort och USB-minne'],'-'),
 'Python-modulen gör det möjligt att integrera X2Go-klientstöd i Python-program genom ett Python-baserat X2Go-klient-API för Python 3.']),
'libghc-cryptonite-dev':('kryptografiska primitiver',[
 ('En samling kryptografiska primitiver:',[
  'Symmetriska chiffer: '+CRYPTO_CIPHERS+'.',
  'Hashfunktioner: SHA1, SHA2, SHA3, SHAKE, MD2, MD4, MD5, Keccak, Skein, RipeMD, Tiger, Whirlpool och Blake2',
  'MAC: HMAC, KMAC och Poly1305',
  'Asymmetrisk kryptografi: '+CRYPTO_ASYM,
  'Nyckelhärledningsfunktioner: PBKDF2, Scrypt, HKDF, Argon2, BCrypt och BCryptPBKDF',
  'Kryptografisk slumptalsgenerering: systementropi och deterministisk slumptalsgenerator',
  'Datarelaterat: Anti-Forensic Information Splitter (AFIS)'],'-'),
 'Paketet strävar efter att tillhandahålla en mycket omfattande uppsättning kryptografiska funktioner för alla.',
 'Paketet tillhandahåller ett bibliotek för programmeringsspråket Haskell. Mer information om Haskell finns på http://www.haskell.org/.']),
'auto-cpufreq':('Automatisk optimering av CPU-hastighet och strömförbrukning i Linux',[
 'auto-cpufreq optimerar automatiskt processorhastighet och strömförbrukning i Linux. Det övervakar en bärbar dators batteristatus, CPU-användning, CPU-temperatur och systembelastning. Processorns frekvensregulator och turboläge justeras automatiskt för att förbättra batteritiden utan att försämra svarstiden.',
 ('Funktioner:',[
  'Direkt övervakning av CPU-frekvens totalt och per kärna, användning, temperatur, batteristatus och systembelastning;','Automatisk hantering av frekvensregulator och turboläge utifrån dessa uppgifter;','En beständig systemd-demon för kontinuerlig optimering;','Ett valfritt grafiskt GTK-gränssnitt (GUI), auto-cpufreq-gtk, som kräver python3-gi.'])]),
'bashacks':('samling användbara Bash-skript för programmerare',[
 'Paketet är avsett för programmerare, säkerhetsanalytiker och andra användare som behöver utföra åtgärder på låg nivå. Den största fördelen med bashacks är kortare kommandon för uppgifter i terminalen.',
 ('Det hjälper användaren med:',[
  'Felidentifiering: kan visa felmeddelanden och avsluta körningen vid fel.','Argumenthantering: förenklar hantering av argument i skript med stöd för kommandoradsalternativ.','Meddelandeloggning: gör det enkelt för skript att skapa loggar med olika detaljnivåer.','Förenklad villkorlig körning: förenklar uttrycksbaserade kommandon utan komplicerade Bash-konstruktioner.','Förbättrad stränghantering: tillför funktioner för att till exempel ta bort blanksteg.','Hantering av arrayer: gör det enklare att lägga till, ta bort och kontrollera element i Bash-arrayer.','Validering av variabler: kontrollerar att variabler har rätt inställningar före användning.'],'-')]),
'cnee':('Verktyg för att spela in och spela upp X-händelser – kommandoradsversion',[
 'GNU Xnee är en samling program som kan spela in, spela upp och distribuera användaråtgärder i X11-miljön. Det fungerar som en robot som kan upprepa det du just gjorde.',
 ('Xnee kan användas för att:',[
  'automatisera tester','demonstrera program','distribuera åtgärder','spela in och spela upp makron','skriva in en fil på nytt'],'-'),
 'Paketet innehåller kommandoradsversionen av Xnee.']),
'dpf-plugins-clap':('Ljudinsticksmoduler från DISTRHO (CLAP)',[
 'En samling DPF-baserade insticksmoduler i CLAP-format.',
 ('Följande insticksmoduler och paket ingår:',DPF_NAMES,'-')]),
'geany-plugin-latex':('insticksmodul med förbättrat LaTeX-stöd för Geany',[
 ('GeanyLaTeX är en insticksmodul för utvecklingsmiljön Geany (IDE) som förbättrar arbetet med LaTeX. Funktioner:',[
  'Guide för att skapa ett nytt LaTeX-dokument','Gränssnitt för enkel inmatning av \\ref{} och \\label{}','Enkel infogning av specialtecken och miljöer via insticksmodulens meny','Stöd för att lägga till nya poster i en BibTeX-databas','Verktygsfält med vanliga formateringsalternativ','Massersättning och ersättning vid inmatning av specialtecken']),
 'Geany är en liten och lättviktig integrerad utvecklingsmiljö som använder verktygslådan Gtk+.']),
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
 out=ROOT/'DDTP-fallback-structured-reviewed-007-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
