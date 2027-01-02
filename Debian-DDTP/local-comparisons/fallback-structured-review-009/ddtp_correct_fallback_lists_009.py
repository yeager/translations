#!/usr/bin/env python3
"""Ninth bounded exact-source structured fallback review; local only."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-fallback-structured-advisory-007.json'
MURASAKI_INTRO='Murasaki är ett snabbt och skalbart verktyg för att hitta homologi mellan flera stora genom med metoder från formell språkteori. Det möjliggör global multipel alignering av hela genom. Det stöder frömönster med luckor och obegränsad längd samt unik filtrering baserad på TF-IDF.'
MURASAKI_FEATURES=('Murasaki är ett program för ankare vid alignering som är:',[
 'Mycket snabbt (17 CPU-timmar för hela människans och musens genom med 40 noder: 52 minuter faktisk tid)','Skalbart (kan parallelliseras fritt över flera noder med MPI; även en enda nod med 16 GB RAM kan hantera mer än 1 Gbp sekvens)','Utan begränsning av mönsterlängden','Tolerant mot upprepningar','Utrustat med intelligent brusreducering'])
CORRECTIONS={
'libjasypt-java':('Java-bibliotek för enkel kryptering på hög nivå',[
 'Jasypt är ett Java-bibliotek som låter utvecklare lägga till grundläggande krypteringsfunktioner i projekt.',
 ('Det erbjuder:',[
  'Säkra, standardbaserade tekniker för både enkelriktad och dubbelriktad kryptering.','Genomskinlig integrering med Hibernate.','Integrering med Spring-baserade program och genomskinlig integrering med Spring Security.','Inbyggda funktioner för att kryptera programinställningar, till exempel datakällor.','Särskilda funktioner för snabb kryptering i system med flera processorer eller kärnor.','Ett öppet API som kan användas med valfri JCE-leverantör.'])]),
'liblensfun-bin':('Bibliotek för objektivkorrigering – verktyg',[
 ('Lensfun är en databas med öppen källkod över fotografiska objektiv och deras egenskaper. Den innehåller tre slags objekt:',[
  'fattningar','kameror','objektiv']),
 ('Den används i olika fotoprogram för att korrigera:',[
  'distorsion','tvärgående, även kallad lateral, kromatisk aberration','vinjettering','objektivets färgbidrag, till exempel gulaktiga eller blåaktiga bilder']),
 'Den gör det möjligt att läsa databasen och söka efter specifika uppgifter.',
 'Paketet innehåller verktygen.']),
'libsdl-kitchensink1':('FFmpeg- och SDL2-bibliotek för ljud- och videouppspelning',[
 ('Det ger FFmpeg-baserad ljud- och videouppspelning för SDL med följande funktioner:',[
  'Avkodning av video och ljud med FFmpeg','Överföring av videodata till SDL-texturer','Överföring av ljuddata i vanliga sammanflätade mono- och stereoformat','Automatisk omvandling av ljud och video till SDL2-vänliga format','Synkronisering av video och ljud med klockan','Sökning framåt och bakåt','Stöd för bitmappsundertexter och libass'],'-'),
 'Paketet innehåller det delade biblioteket.']),
'libvisualvm-jni':('Allt-i-ett-verktyg för felsökning av Java (JNI-bibliotek)',[
 'VisualVM är ett grafiskt verktyg som förenar flera JDK-kommandoradsverktyg och lättviktsfunktioner för profilering. Det är avsett för både produktion och utveckling och förbättrar övervakning och prestandaanalys av Java SE-plattformen.',
 ('VisualVM är avsett för:',[
  'Programutvecklare: övervaka och profilera program, skapa tråddumpar och granska heapdumpar.','Systemadministratörer: övervaka och styra Java-program i hela nätverket.','Användare av Java-program: skapa felrapporter med all nödvändig information.'],'-'),
 'Paketet innehåller den arkitekturspecifika delen för Java Native Interface (JNI).']),
'libwiretap-dev':('bibliotek för filer med nätverkspaket – utvecklingsfiler',[
 'Wiretap är en del av Wireshark-projektet. Biblioteket kan läsa och skriva flera filformat för inspelade nätverkspaket.',
 ('Följande format stöds:',[
  'Libpcap','Sniffer','LANalyzer','Network Monitor','”snoop”','”iptrace”','Sniffer Basic (NetXRay)/Windows Sniffer Pro','RADCOM WAN/LAN Analyzers','Lucent/Ascend access products','HP-UX nettl','Toshiba ISDN Router','ISDN4BSD-verktyget ”i4btrace”','Cisco Secure Intrusion Detection System iplogging facility','pppd-loggar (filer i pppdump-format)','VMS TCPTRACE','DBS Etherwatch (textformat)','Catapult DCT2000 (.out-filer)']),
 'Wiretap har två begränsningar: det saknar filtreringsfunktion och kan inte själv spela in nätverkspaket.',
 'Paketet innehåller det statiska biblioteket och C-headerfilerna.']),
'murasaki':('verktyg för att hitta homologi mellan flera stora genom',[
 MURASAKI_INTRO,MURASAKI_FEATURES]),
'murasaki-common':('verktyg för att hitta homologi mellan stora genom (gemensamma filer)',[
 MURASAKI_INTRO,MURASAKI_FEATURES,
 'Paketet innehåller filer som är gemensamma för murasaki med en processorkärna och murasaki-mpi med flera kärnor.']),
'sip-tools':('Kommandoradsverktyg för att skapa Python-bindningar till C/C++',[
 'SIP är en uppsättning verktyg som gör det enkelt att skapa Python-bindningar till C- och C++-bibliotek.',
 ('Paketet innehåller följande kommandoradsverktyg:',[
  'sip-build','sip-distinfo','sip-install','sip-module','sip-sdist','sip-wheel'],'-')]),
'wsjtx-improved':('Amatörradiokommunikation med svaga signaler (förbättrad PLUS-version)',[
 'WSJT-X implementerar amatörradioprotokoll eller lägen som heter FST4, FST4W, FT4, FT8, JT4, JT9, JT65, Q65, MSK144 och WSPR samt Echo, som används för att upptäcka och mäta de egna radiosignaler som reflekteras från månen. Lägena är avsedda för tillförlitliga och bekräftade radioförbindelser (QSO) vid extremt svaga signaler.',
 'JT4, JT9 och JT65 använder nästan samma meddelandestruktur och källkodning, med effektiv komprimering av standardmeddelanden för korta QSO. De använder tidsstyrda 60-sekunders sändnings-/mottagningssekvenser (T/R) synkroniserade med UTC. JT4 och JT65 utformades för kommunikation via månreflektion (EME) på VHF-, UHF- och mikrovågsbanden. JT9 är optimerat för MF- och HF-banden. Det är omkring 2 dB känsligare än JT65 och använder mindre än 10 procent av bandbredden. Q65 har underlägen med många olika sekvenslängder och tonavstånd.',
 'FT4 och FT8 fungerar på liknande sätt men använder T/R-cykler på endast 7,5 respektive 15 sekunder. MSK144 är avsett för kommunikation via meteorspår på VHF-banden. Dessa lägen har utökade meddelandeformat med stöd för ovanliga anropssignaler och vissa populära tävlingar.',
 'FST4 och FST4W är särskilt avsedda för LF- och MF-banden. Där är deras grundkänslighet bättre än för andra WSJT-X-lägen med samma sekvenslängd och närmar sig de teoretiska gränserna för respektive informationshastighet. FST4 är optimerat för tvåvägs-QSO, medan FST4W används för fyrsändarliknande sändningar av WSPR-meddelanden. Till skillnad från lägen som EbNaut kräver de inte strikt, oberoende tidssynkronisering och faslåsning.',
 'WSPR-läget använder ett protokoll för att undersöka möjliga utbredningsvägar med sändningar med låg effekt. WSPR är fullständigt implementerat i WSJT-X, inklusive programmerbart bandhopp.',
 'wsjt-x_improved är en utökad version av WSJT-X av Joe Taylor K1JT, Steve Franke K9AN, Bill Somerville G4WJS och andra.',
 ('Ytterligare funktioner i ”improved PLUS”-versionen:',[
  'Markering av CQ- och 73/RR73-meddelanden','Lägesknappar för snabb växling mellan vanliga lägen','Bandhopp för FT8, FT4, Q65 och MSK144','FT8- och FT4-avkodare optimerade för DX','Minskning av felaktiga avkodningar (FDR)','”Wait and Reply” och ”Wait and Call”','Full duplex-läge, användbart vid satellitkommunikation'])]),
'asterisk-mobile':('Stöd för Bluetooth-telefoner i Asterisk PBX',[
 'Asterisk är en telefonväxel (PBX) med öppen källkod och en verktygssamling för telefoni.',
 ('Paketet ger stöd för att ansluta Bluetooth-enheter till Asterisk PBX. Det gör att du kan:',[
  'Ringa och ta emot PSTN-samtal och skicka och ta emot SMS via en Bluetooth-telefon.','Använda en Bluetooth-telefonlur som lokal telefon ansluten till telefonväxeln.']),
 'Mer information om Asterisk PBX finns i paketet Asterisk.']),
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
 out=ROOT/'DDTP-fallback-structured-reviewed-009-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
