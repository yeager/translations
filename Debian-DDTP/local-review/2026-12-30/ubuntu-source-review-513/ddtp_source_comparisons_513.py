"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'ruby-connection-pool':('Allmän anslutningspool för Ruby',
 wrap('MongoDB har en egen anslutningspool. ActiveRecord har en egen anslutningspool. Det här är en allmän anslutningspool som kan användas med vad som helst, exempelvis Redis, Dalli och andra Ruby-nätverksklienter.')),
 'ruby-term-ansicolor':('Ruby-bibliotek som färglägger strängar med ANSI-escapesekvenser',
 wrap('Ett litet Ruby-bibliotek som färglägger strängar med ANSI-escapesekvenser. Det går att använda konstanter eller unära funktioner. Blockformer återställer också automatiskt färgerna när blocket avslutas. Det går även att använda den här modulen som en mixin för klasser av objekt som svarar på :to_str, exempelvis String.')+P+wrap('Det här paketet ingår i Ruby library extras, ett tillägg till Rubys standardbibliotek.')),
 'ruby-tins':('Bibliotek med användbara verktyg i Ruby',
 wrap('Allt sådant som inte är bra eller stort nog för ett riktigt bibliotek.')+P+wrap('Några exempel på verktyg:')+'\n'+bullets(['Round – något mer mångsidig avrundning för Ruby.','Null – implementation av null object-mönstret i Ruby.','SecureWrite – skriv atomärt till en fil.'],'*')),
 'snmptrapfmt':('Konfigurerbar demon för hantering av SNMP-meddelanden åt snmpd',
 wrap('Det här paketet innehåller en konfigurerbar demon för hantering av SNMP-traps åt snmpd. Utdata från demonen kan anges via en konfigurationsfil och skrivas till en loggfil eller till syslog-demonen. När paketet installeras ändras konfigurationsfilen för demonen snmptrapd för att aktivera hanteraren och den gamla versionen sparas. Demonerna snmpd och snmptrapd startas om.')),
 'timewarrior':('Funktionsrikt verktyg för tidsspårning',
 wrap('Timewarrior är ett verktyg för tidsspårning som erbjuder enkla stoppursfunktioner samt avancerad efterhandsregistrering baserad på kalendern och flexibel rapportering.')),
 'uwsm':('Wayland-sessionshanterare för fristående kompositorer',
 wrap('uwsm (Universal Wayland Session Manager) tillhandahåller ett resurssnålt, modulärt ramverk för sessionshantering i Wayland-miljöer baserat på systemd-användarenheter och olika hjälpverktyg.')+P+wrap('Det hanterar olika sessionsrelaterade uppgifter för fristående Wayland-kompositorer, som:')+'\n'+bullets(['Start från inloggningsskalet eller inloggningshanteraren','Dynamisk inläsning och rensning av miljövariabler för den grafiska sessionen','Sammankoppling av den grafiska sessionens och inloggningssessionens livslängd'],'-')+P+wrap('Det förbereder systemd för att hantera start och livscykel, XDG-autostart och ren avstängning.')+P+wrap('dbus-broker rekommenderas för bättre systemd-integrering och rensning av miljön.')),
 'atftp':('Avancerad TFTP-klient',
 wrap('Interaktiv klient för Trivial File Transfer Protocol (TFTP). Den används främst för att testa och felsöka atftp-servern. En TFTP-klient är vanligtvis inbyggd i UEFI/BIOS och startprogram som pxelinux vid uppstart från ett lokalt nätverk (LAN). atftp-klienten stöder även icke-interaktiv körning för enkel användning i skript.')),
 'bedtools':('Uppsättning verktyg för att jämföra genomiska särdrag',
 wrap('BEDTools-verktygen gör det möjligt att hantera vanliga genomikuppgifter som att hitta överlappande särdrag och beräkna täckning. Verktygen bygger till stor del på fyra vanligt använda filformat, BED, GFF/GTF, VCF och SAM/BAM. Med BEDTools kan man utveckla avancerade rörledningar som besvarar komplicerade forskningsfrågor genom att strömma data mellan flera BEDTools-verktyg.')+P+wrap('Verktyget groupBy distribueras i paketet filo.')),
}
