"""Locally compared Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets

REVIEW = {
 'xutils-dev': ('X Window Systems verktygsprogram för utveckling',
  wrap('xutils-dev innehåller verktygsprogram som distribueras med X Window System och inte kräver X-biblioteken. Många av dem är användbara även på ett system utan installerade X-klienter eller X-servrar.')+
  '\n .\n'+wrap('Programmen i paketet omfattar:')+'\n'+bullets([
   'imake, ett gränssnitt mellan C-processor och make',
   'lndir, ett verktyg som skapar en skuggkatalog med symboliska länkar till ett annat katalogträd',
   'makedepend, ett verktyg för att skapa beroenden i makefiler',
   'makeg, ett verktyg för att skapa felsökningsbara körbara filer'])+
  '\n .\n'+wrap('Paketet innehåller också xorg-macros.m4, en uppsättning makron som används i configure-skript för X.Org-paket.')),
 'eq10q': ('Samling LV2-insticksmoduler',
  wrap('Paketet innehåller följande insticksmoduler:')+'\n'+bullets([
   'eq10q: 10-bandsutjämnare', 'eq6q: 6-bandsutjämnare', 'eq4q: 4-bandsutjämnare',
   'eq1q: 1-bandsutjämnare', 'cs10q: kompressor', 'cs10qm: kompressor med sidokedjeingång',
   'gt10q: gate', 'bassup: bashöjare', 'lr2ms: mitt/sida-matris från LR till MS',
   'ms2lr: mitt/sida-matris från MS till LR'],'*')+
  '\n .\n'+wrap('Alla insticksmoduler finns i mono- och stereoversioner.')+
  '\n .\n'+wrap('Mer information: http://eq10q.sourceforge.net/')),
 'openssh-known-hosts': ('Hämta, filtrera och sammanfoga known_hosts för OpenSSH',
  wrap('Paketet låter dig hämta offentliga värdnycklar från flera källor, filtrera tillhörande värdnamn och sammanfoga dem i en fil som OpenSSH kan använda. Följande insticksmoduler ingår:')+'\n'+bullets([
   'curl (valfri OpenPGP-verifiering)', 'rsync (valfri OpenPGP-verifiering)', 'psql', 'symlink'],'*')+
  '\n .\n'+wrap('Nya insticksmoduler är enkla att skriva.')),
 'nextdns': ('DNS-over-HTTPS-proxyklient för NextDNS och andra DoH-leverantörer',
  wrap('NextDNS CLI är en bakgrundsprocess som fungerar som en lokal DNS-proxy. Den tar emot vanliga DNS-frågor från systemet och vidarebefordrar dem krypterade över HTTPS (DNS-over-HTTPS, DoH) till NextDNS servrar eller någon annan DoH-leverantör.')+
  '\n .\n'+wrap('Den riktar sig främst till routrar och UNIX-baserade system där en resurssnål, helt öppen DoH-klient föredras framför grafiska lösningar.')+
  '\n .\n'+wrap('Vanliga användningsfall är:')+'\n'+bullets([
   'Arbetsstationer och bärbara datorer som behöver krypterad DNS med filtrering och loggning via en NextDNS-profil',
   'Routrar i hem och små kontor som tillhandahåller DNS för hela det lokala nätverket och kopplar frågor till enskilda enheter med namn',
   'Inbyggda system och IoT-system som kör OpenWrt, DD-WRT, Merlin, EdgeOS eller annan routerprogramvara'],'-')+
  '\n .\n'+wrap('Viktigaste funktionerna:')+'\n'+bullets([
   'Transparent DNS-proxy: lyssnar på standardport 53 (UDP och TCP) och kräver inga ändringar i befintliga program',
   'DNS-over-HTTPS med HTTP/2 och TLS 1.3 samt automatiskt val av server med lägst latens',
   'Lokal DNS-cache som minskar latensen och antalet frågor till överordnade servrar',
   'Delad DNS: vidarebefordrar vissa domäner till angivna resolvrar och resten till NextDNS',
   'Routerläge: lyssnar på alla gränssnitt och betjänar hela det lokala nätverket, med koppling av frågor till enheter via ARP-, NDP-, mDNS- och DHCP-upptäckt',
   'Automatisk återgång till vanlig DNS vid start och vid upptäckt av inloggningsportaler för att inte bryta anslutningen',
   'Kompatibel med alla DoH-leverantörer. Avancerad filtrering och analys kräver ett NextDNS-konto (https://nextdns.io)'],'-')),
 'libjfreechart-java': ('Diagrambibliotek för Java',
  wrap('JFreeChart är ett fritt Java-klassbibliotek för att skapa diagram, däribland:')+'\n'+bullets([
   'Cirkeldiagram (2D och 3D)', 'Stapeldiagram (vanliga och staplade, med valfri 3D-effekt)',
   'Linjediagram och ytdiagram', 'Spridningsdiagram och bubbeldiagram',
   'Tidsserier, högsta/lägsta/öppnings-/stängningskurser och ljusstakediagram',
   'Kombinationsdiagram', 'Pareto-diagram', 'Gantt-scheman',
   'Vinddiagram, mätardiagram och symboldiagram', 'Waferkartor'],'*')),
 'dh-exec': ('Skript som hjälper till med körbara debhelper-filer',
  wrap('Debhelper (i kompatibilitetsnivå 9 och högre) tillåter körbara konfigurationsfiler och använder utdata från sådana skript som om den vore konfigurationsfilens innehåll.')+
  '\n .\n'+wrap('För att underlätta och standardisera de vanligaste uppgifterna tillhandahåller paketet några lösningar för att skapa sådana körbara skript:')+
  '\n .\n'+bullets([
   'Ett sätt att underlätta variabelsubstitution från miljövariabler eller dpkg-architecture',
   'Möjlighet att filtrera filer efter arkitektur eller byggprofil i en enda debhelper-kontrollfil',
   'En utökning av dh_install och dh_installman med möjlighet att byta namn på filer'],'*')),
}

_s, _l = REVIEW['openssh-known-hosts']
REVIEW['openssh-known-hosts'] = (_s, _l.replace('\\n .\\n', '\\n'))
_s, _l = REVIEW['nextdns']
REVIEW['nextdns'] = (_s, _l.replace('grafiska lösningar', 'grafiska användargränssnitt (GUI)'))
_s, _l = REVIEW['openssh-known-hosts']
_nl = chr(10)
REVIEW['openssh-known-hosts'] = (_s, _l.replace(_nl+' .'+_nl, _nl))
