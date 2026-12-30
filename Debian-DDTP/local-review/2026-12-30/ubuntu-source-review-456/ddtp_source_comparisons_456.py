"""Locally compared desktop, time and data utility descriptions."""
from ddtp_source_comparisons_446 import wrap,paras,bullets

REVIEW={
 'retroarch-assets':('RetroArch-resurser för Ozone, GLUI, RGUI och XMB',
  wrap('Det här paketet installerar resurser som behövs för RetroArch, exempelvis menydrivrutiner.')+
  '\n .\n'+bullets([
   'Ozone är standardgränssnittet. Dess enkla menystruktur gör det lätt att använda.',
   'GLUI är ett gränssnitt för pekskärmsenheter. Det fungerar bra på telefoner och surfplattor.',
   'RGUI är ett enkelt gränssnitt som fungerar bra på enheter med låg prestanda. Det infördes ursprungligen i Wii-portningen av RetroArch för att ge en konsolupplevelse där allt styrs med en handkontroll. RGUI anpassades senare för PC- och mobilportningarna.',
   'XMB är det klassiska ikonstyrda gränssnittet som är upplagt på ett sätt som liknar vissa system från den sjunde generationen. Det passar bäst för liggande bredbild på TV eller bildskärm där en styrspak eller styrkors är det främsta inmatningssättet.'],'*')),
 'hyprland-guiutils':('Grafiska verktyg (GUI) för Hyprland',
  paras('Grafiska hjälpverktyg, såsom dialogrutor och skärmar för uppdateringar och donationer, som används av Hyprland.',
        'Det här paketet ersätter hyprland-qtutils.')),
 'zabbix-web-service':('Zabbix nätverksövervakning – webbtjänst',
  wrap('Zabbix är ett server/klient-system för nätverksövervakning med många funktioner. Det kan användas för:')+
  '\n .\n'+bullets(['Övergripande övervakning av IT-tjänster',
   'Centraliserad övervakning av servrar och program','Övervakning av SNMP-aktiverade enheter',
   'Prestandaövervakning av bland annat processbelastning, nätverksaktivitet, diskaktivitet, minnesanvändning och operativsystemsparametrar',
   'Datavisualisering'],'*')+'\n .\n'+
  wrap('Det här paketet tillhandahåller en webbtjänst för olika uppgifter med en webbläsare utan grafiskt gränssnitt.')),
 'liblibrary-callnumber-lc-perl':('Hjälpfunktioner för Library of Congress-hyllsignum',
  wrap('Library::CallNumber::LC är främst utformat för normalisering av hyllsignum med följande mål:')+
  '\n .\n'+bullets([
   'De normaliserade hyllsignumen ska vara jämförbara för korrekt sortering.',
   'Det normaliserade hyllsignumet ska vara så kort som möjligt så att jokerteckensökningar förankrade till vänster fungerar. En sökning på ”A11*” ska exempelvis ge alla A11-signum.',
   'Ett intervall som definieras av start_of_range och end_of_range ska vara korrekt, förutsatt att strängen för intervallets slut verkligen är ett vänsterprefix.'],'*')+
  '\n .\n'+wrap('Den sista punkten behöver förklaras. Om någon anger intervallet A-AZ menas egentligen A till AZ9999.99. Metoden end_of_range fyller vid behov ut det angivna hyllsignumet till tre cutters. Normaliseringen i end_of_range är inte avsedd att motsvara något i verkligheten.')),
 'linuxptp':('Implementation av Precision Time Protocol (PTP, IEEE1588) för Linux',
  wrap('Linuxptp är en implementation av Precision Time Protocol (PTP) enligt IEEE-standard 1588 för Linux. Funktionerna omfattar:')+
  '\n'+bullets([
   'Stöd för tidsstämpling i maskinvara och programvara via Linux-sockelalternativet SO_TIMESTAMPING.',
   'Stöd för Linux-undersystemet PTP Hardware Clock (PHC) genom familjen clock_gettime-anrop, inklusive det nya systemanropet clock_adjtimex.',
   'Implementation av Boundary Clock (BC) och Ordinary Clock (OC).',
   'Transport via UDP/IPv4, UDP/IPv6 och rå Ethernet (lager 2).',
   'Stöd för IEEE 802.1AS-2011 i rollen som ändstation.'],'*')+
  '\n .\n'+wrap('PTP ger högre precision och snabbare synkronisering än NTP även utan maskinvarustöd. Med maskinvarustöd kan precision under en mikrosekund förväntas. NTP är avsett för WAN, medan PTP är utformat för LAN-miljöer och använder UDP-multicast.')),
 'python3-sabctools':('C-implementationer av funktioner som används i SABnzbd',
  wrap('Den här modulen innehåller fyra huvudsakliga grupper av C-implementationer som används i SABnzbd:')+'\n'+bullets([
   'Avkodning och kodning av yEnc med SIMD-rutiner','CRC32-beräkningar',
   'Icke-blockerande läsning från SSL-socklar','Markering av filer som glesa'],'*')),
 'maildir-utils':('Verktyg för Maildir (uppströmsnamn mu)',
  wrap('mu är en uppsättning verktyg för att hantera Maildir, särskilt indexering och sökning.')+'\n'+bullets([
   'mu index – söker rekursivt igenom en samling e-postmeddelanden och lagrar informationen i en databas.',
   'mu find – söker efter meddelanden enligt angivna sökvillkor.',
   'mu mkmdir – skapar en ny Maildir.'],'-')+'\n .\n'+
  wrap('mu använder libgmime för att tolka meddelanden och Xapian för att lagra meddelandedata.')),
 'python3-lazy-object-proxy':('Snabb och mångsidig proxy för lata objekt för Python 3',
  wrap('En proxy för ett lat objekt omsluter ett anropbart objekt men skjuter upp anropet tills objektet faktiskt behövs och cachar sedan resultatet.')+
  '\n .\n'+wrap('Sådana objekt är användbara för att lösa olika beroendeproblem, till exempel:')+
  '\n .\n'+bullets(['Objekt som behöver cirkulära referenser till varandra, men i olika skeden. För att skapa Foo behövs en instans av Bar. Bar behöver en instans av Foo i några av sina metoder, men inte vid konstruktionen. Känns cirkulära importer bekanta?',
   'Prestandakänslig kod där du inte vet i förväg vad du kommer att använda och vill slippa allokera alla resurser från början, eftersom du vanligtvis bara behöver några få.'],'*')+
  '\n .\n'+wrap('Det här paketet innehåller Python 3-versionen av lazy-object-proxy.')),
}
# The source separates the two examples with a DDTP paragraph separator.
_short, _long = REVIEW['python3-lazy-object-proxy']
_long = _long.replace('\n  * Prestandakänslig kod', '\n .\n  * Prestandakänslig kod')
REVIEW['python3-lazy-object-proxy'] = (_short, _long)
