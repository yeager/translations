"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libhugetlbfs-bin':('Verktyg som förenklar användningen av hugetlbfs',
 wrap('libhugetlbfs är ett bibliotek som ger enkel åtkomst till stora minnessidor. Det är ett omslag kring filsystemet hugetlbfs. Program kan använda stora minnessidor för att tillgodose malloc()-anrop utan att kompileras om genom att använda LD_PRELOAD.')+P+
 wrap('Paketet tillhandahåller följande verktyg i användarrymden för att underlätta användning, miljöinställning och styrning av stora minnessidor:')+P+
 wrap('hugeadm: Konfigurera systemets pooler av stora minnessidor.')+'\n'+wrap('hugectl: Styra principen för att använda stora minnessidor för text, data och malloc().')+'\n'+wrap('hugeedit: Ange standardprincipen för att använda stora minnessidor för text och data.')+'\n'+wrap('pagesize: Skriv ut de sidstorlekar som systemet stöder.')),
'libinline-c-perl':('Stöd för C i Inline',
 wrap('Inline::C är en modul som låter dig skriva Perl-subrutiner i C.')+P+
 wrap('Modulen Inline stöder flera programspråk och varje språk har sin egen stödmodul. Den här modulen gör det möjligt att använda Inline med programspråket C.')),
'libmaven-shared-incremental-java':('Verktyg för inkrementella byggen i Maven',
 wrap('Det här projektet tillhandahåller olika verktygsklasser och plexus-komponenter för stöd för inkrementella byggen i Maven-insticksmoduler.')),
'libmixin-linewise-perl':('Modul för allmänna filin- och utmatningsåtgärder',
 wrap('Mixin::Linewise är en Perl-modul som tillhandahåller ett allmänt ramverk för in- och utmatningsåtgärder. Det kan öppna filer för in- och utmatning, konvertera strängar till objekt av typen handtag och mer.')+P+
 wrap('Med klasserna Reader och Writer kan du bara skriva en metod för att hantera vanliga handtag och låta modulerna sköta resten, exempelvis metoder för strängar och filnamn.')),
'libnet-cpp2':('C++11-bibliotek för nätverk, körningsbibliotek',
 wrap('Net-Cpp är ett enkelt och okomplicerat nätverksbibliotek för C++11.')+P+
 wrap('Det här paketet innehåller körningsbiblioteken för net-cpp.')),
'libnet-upnp-perl':('Perl-tillägg för UPnP',
 wrap('Net::UPnP ger stöd för program som kontaktar andra enheter via UPnP-protokollen.')+P+
 wrap('Följande moduler stöds:')+'\n'+bullets(['Net::UPnP::AV::Container','Net::UPnP::AV::Content','Net::UPnP::AV::Item','Net::UPnP::AV::MediaServer','Net::UPnP::ActionResponse','Net::UPnP::ControlPoint','Net::UPnP::Device','Net::UPnP::GW::Gateway','Net::UPnP::HTTP','Net::UPnP::HTTPResponse','Net::UPnP::QueryResponse','Net::UPnP::Service'])),
'libodc-0d':('Biblioteket Observational Database Access för ECMWF',
 wrap('ODC är programvara som utvecklats vid ECMWF för att koda och bearbeta observationsdata. Det omfattar en motor för SQL-filtrering och statistik, kommandoradsverktyg och API:er för C/C++ och Fortran.')),
'libplexus-languages-java':('Delade språkfunktioner för Plexus',
 wrap('Plexus Languages underhåller delade språkfunktioner som används av Plexus-komponenterna, exempelvis för att tolka eller extrahera modulinformation på olika sätt för språket Java.')),
'libregexp-common-net-cidr-perl':('Tillhandahåller mönster för CIDR-block',
 wrap('Den här modulen tillhandahåller reguljära uttryck för CIDR-nätblock.')),
'libsmbclient-dev':('Utvecklingsfiler för libsmbclient',
 wrap('Det här paketet tillhandahåller utvecklingsfilerna (statiskt bibliotek och huvudfiler) som krävs för att bygga program mot libsmbclient, ett bibliotek som låter klientprogram kommunicera med Microsoft Windows- och Samba-servrar med protokollet SMB/CIFS.')),
'libtoml-tiny-perl':('Minimal TOML-tolk och serialiserare i ren Perl',
 wrap('TOML::Tiny implementerar en tolk och generator i ren Perl för dataformatet TOML (https://github.com/toml-lang/toml). Den följer för närvarande TOML v5 (med några förbehåll) och stöder nyare ändringar på väg mot v6.')+P+
 wrap('TOML::Tiny strävar efter att behålla ett gränssnitt som är kompatibelt med modulerna TOML och TOML::Parser och kan till och med användas för att åsidosätta $TOML::Parser.')),
'lomiri-common':('Skalet för Lomiri Operating Environment (gemensamma filer)',
 wrap('Skalet för Lomiri Operating Environment är optimerat för pekbaserad interaktion mellan människa och dator, men stöder också konvergens, det vill säga växling mellan surfplatte-/telefonläge och skrivbordsläge. Lomiri är användarskalet som driver mobila enheter med Ubuntu Touch.')+P+
 wrap('Det här paketet innehåller QML-, grafik- och språkområdesfilerna för lomiri.')),
}
