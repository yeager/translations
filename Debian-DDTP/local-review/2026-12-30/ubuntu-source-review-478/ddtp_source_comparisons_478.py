"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
P='\n .\n'
REVIEW={
 'connman-vpn':('Demon för Intel Connection Manager – VPN-demon',
 wrap('Linux Connection Manager-projektet tillhandahåller en demon för hantering av internetanslutningar i inbyggda enheter som kör Linux. Connection Manager är utformat för att vara resurssnålt. Systemet är helt modulärt och kan utökas med insticksmoduler som gör det enkelt att anpassa och ändra det för olika användningsfall.')+P+
 wrap('ConnMan tillhandahåller IPv4- och IPv6-anslutningar via:')+'\n'+bullets(['Ethernet','Wi-Fi med wpasupplicant','Mobilnät med oFono','Bluetooth med bluez'],'*')+P+
 wrap('ConnMan implementerar DNS-uppslagning och cachelagring, DHCP-klienter för IPv4 och IPv6, hantering av länklokala IPv4-adresser och internetdelning till klienter via USB, Ethernet, Wi-Fi, mobilnät och Bluetooth.')+P+
 wrap('Det här paketet innehåller connmans VPN-demon. ConnMan VPN-demonen hanterar VPN-anslutningar åt connmand och startar och stoppar olika VPN-klientprogram. Demonen kan även köras fristående utan connmand.')),
 'libspf2-dev':('Huvudfiler och utvecklingsbibliotek för libspf2',
 wrap('libspf2 implementerar Sender Policy Framework, en del av protokollparet SPF/SRS. Biblioteket låter e-postsystem som Sendmail, Postfix, Exim, Zmailer och MS Exchange kontrollera SPF-poster och säkerställa att e-posten är auktoriserad av den domän som den kommer från. Detta förhindrar förfalskning av e-post, något som ofta används av skräppostavsändare, bedragare och e-postvirus eller maskar.')+P+wrap('Det här paketet innehåller huvudfilerna och utvecklingsbiblioteken.')),
 'libturbojpeg0-dev':('Utvecklingsfiler för TurboJPEG-biblioteket',
 wrap('Biblioteket libjpeg-turbo hanterar JPEG-filer.')+P+wrap('libjpeg-turbo är en JPEG-kodek som använder SIMD-instruktioner (MMX, SSE2, NEON) för att påskynda grundläggande JPEG-komprimering och dekomprimering på x86-, x86-64- och ARM-system.')+P+wrap('Det här paketet innehåller det statiska biblioteket, huvudfiler och dokumentation för TurboJPEG-biblioteket.')),
 'bluez-test-tools':('Testverktyg för BlueZ',
 wrap('Det här paketet innehåller testverktyg för BlueZ.')+P+wrap('BlueZ är den officiella Bluetooth-protokollstacken för Linux. Det är ett projekt med öppen källkod som distribueras under GNU General Public License (GPL).')),
 'soapysdr0.8-module-lms7':('Stöd för Lime Microsystems LMS7-enheter i SoapySDR',
 wrap('Lime Suite är en samling program som stöder maskinvara baserad på Lime Microsystems LMS7-radiosändtagare, till exempel LimeSDR, LMS7002M UNITE-kortet eller Novena med LMS7-radiokort.')+P+wrap('Det här paketet innehåller en SoapySDR-modul för att sända och ta emot med LMS7-baserad maskinvara.')),
 'lvm2-lockd':('Låsningstjänst för LVM',
 wrap('Detta är LVM2, en omskrivning av The Linux Logical Volume Manager. LVM stöder volymhantering på företagsnivå för diskar och disksystem genom att gruppera valfria diskar i volymgrupper. Volymgruppernas totala kapacitet kan tilldelas logiska volymer, som nås som vanliga blockenheter.')+P+wrap('LVM-kommandon använder lvmlockd för att samordna åtkomst till delad lagring.')),
 'discount':('Implementation av märkspråket Markdown i C',
 wrap('Discount är en implementation av John Grubers märkspråk Markdown. Det implementerar hela språket som beskrivs i dokumentet om Markdown-syntax och klarar testsviten för Markdown 1.0.')+P+wrap('Det här paketet tillhandahåller de körbara programmen för discount.')),
 'xdp-tools':('Bibliotek och verktyg för XDP',
 wrap('Ett bibliotek för att arbeta med funktionen eXpress Data Path i Linux-kärnan samt en samling verktyg och exempelkod som använder biblioteket.')+P+wrap('Det här paketet tillhandahåller verktyg för XDP-ekosystemet.')),
}
