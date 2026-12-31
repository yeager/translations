"""Contextual Swedish translations of cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'pcb-rnd-extra':('Extra åtgärdskommandon och valfria funktioner',
 wrap('Justera objekt till rutnätet, optimera ledningsbanor, redigera typsnitt, kombinera polygoner, numrera om delkretsar och tillämpa leverantörens borrmappning.')),
'pcb-rnd-io-alien':('Filformat för andra PCB-layoutverktyg',
 wrap('Läs in och/eller spara kort i filformat som stöds av andra EDA-verktyg, till exempel KiCAD, Eagle och protel/autotrax.')),
'pcb-rnd-lib-io':('Stödbibliotek för externa filformat',
 wrap('Tillhandahåller generella tolkar på låg nivå (till exempel en s-uttryckstolk) för I/O-insticksmoduler som behöver hantera externa filformat.')),
'plasma-bigscreen':('Plasma Bigscreen för TV-apparater',
 wrap('En stor startmeny som ger enkel åtkomst till alla installerade program och färdigheter. Kan styras med rösten eller en TV-fjärrkontroll. Projektet använder olika komponenter med öppen källkod som Plasma Bigscreen, Mycroft AI och libcec.')+P+
 wrap('Röststyrning')+'\n'+wrap('Bigscreen stöder Mycroft AI, en fri röstassistent med öppen källkod som kan köras helt decentraliserat på din egen server.')+P+
 wrap('Styr din TV via CEC')+'\n'+wrap('Consumer Electronics Control är en standard för att styra enheter via HDMI. Använd din vanliga TV-fjärrkontroll eller en fjärrkontroll med inbyggd mikrofon för röststyrning och valfri musimitation.')+P+
 wrap('Kommer snart:')+'\n'+wrap('Röstprogram')+'\n'+wrap('Hämta nya program (även kallade färdigheter) till din Bigscreen eller lägg till egna som andra kan ha glädje av.')),
'plc-utils-extra':('Utökad HomePlug Powerline-verktygslåda för Atheros-kretsar',
 wrap('Ytterligare verktyg och hjälpprogram som kan vara användbara för maskinvaruingenjörer och programvaruutvecklare som arbetar med Atheros Powerline-kretsuppsättningar och protokollen HomePlug 1.0 och HomePlug AV (IEEE-802.3).')),
'poweralertd':('Liten demon som aviserar ändringar i enheter med batterier',
 wrap('poweralertd ger dig strömförsörjningsaviseringar när du behöver dem med hjälp av UPower och freedesktops aviseringsprotokoll.')),
'python3-axolotl':('Python 3-portning av libaxolotl-android',
 wrap('Det här är en Python 3-portning av paketet libaxolotl-android som ursprungligen skrevs av Moxie Marlinspike. Biblioteket Libaxolotol definieras som ett spärrhakningsprotokoll med framåtsekretess som fungerar i synkrona och asynkrona meddelandemiljöer.')),
'python3-durationpy':('Konvertering mellan datetime.timedelta och Gos Duration-strängar',
 wrap('Durationpy är ett lättviktigt Python-verktyg för dubbelriktad konvertering mellan datetime.timedelta-objekt och tidslängdssträngar i Go-stil (till exempel ”4h3m2s1ms”). Det fyller ett specifikt behov vid samverkan med system eller konfigurationsformat som använder Gos time.Duration-syntax genom att låta Python-kod tolka och skapa sådana strängar direkt.')),
'python3-espeak':('Python-bindningar för eSpeak',
 wrap('eSpeak är en talsyntes i programvara för engelska och vissa andra språk.')+P+
 wrap('eSpeak ger engelskt tal av god kvalitet. Det använder en annan syntesmetod än andra TTS-motorer med öppen källkod och låter ganska annorlunda. Det låter kanske inte lika naturligt eller ”mjukt”, men vissa tycker att artikulationen är tydligare och lättare att lyssna på under långa perioder.')+P+
 wrap('Det här paketet innehåller bindningar för att använda eSpeak inifrån Python-program.')+P+
 wrap('Observera att python-espeak fortfarande befinner sig i ett tidigt skede. Det är ofullständigt och API:et kan ändras i framtida versioner.')),
'python3-etelemetry':('Lättviktig Python 3-klient för kommunikation med etelemetry-servern',
 wrap('Det här Python 3-paketet tillhandahåller ett lättviktigt klientgränssnitt i Python 3 för kommunikation med etelemetry-servern. Det kan användas av nipy eller nipype.')),
'python3-olm':('Kryptografisk Double Ratchet – Python-bindningar',
 wrap('Olm är en implementation av den kryptografiska Double Ratchet-mekanismen som beskrivs på https://whispersystems.org/docs/specifications/doubleratchet/, skriven i C och C++11 och tillgänglig genom ett C-API.')+P+
 wrap('Det här biblioteket innehåller också en implementation av den kryptografiska Megolm-mekanismen som är avsedd för krypterade meddelandeprogram där varje meddelande kan ha ett stort antal mottagare, vilket utesluter användning av direkt kryptering mellan parter som Olm.')+P+
 wrap('Megolm är systemet för totalsträckskryptering i kommunikationsprotokollet Matrix.')+P+
 wrap('Det här paketet innehåller Python 3-bindningarna för libolm.')),
'python3-slowapi':('Bibliotek för hastighetsbegränsning för Starlette och FastAPI',
 wrap('Slowapi är inspirerat av biblioteket Flask-Limiter och låter dig begränsa förfrågningsfrekvensen vid API-slutpunkter för att förhindra missbruk, säkerställa rättvis användning och bidra till att upprätthålla systemets stabilitet.')),
}
