"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'claws-mail-pdf-viewer':('Visare för PDF- och PostScript-bilagor för Claws Mail',
 wrap('Den här insticksmodulen låter Claws Mail visa PDF- och PostScript-filer som bifogats meddelanden i meddelandefönstret.')+P+
 wrap('PostScript kräver att verktyget ”gs” finns tillgängligt för konvertering, annars kan insticksmodulen bara visa PDF-bilagor.')),
'darcula':('Mörkt utseende för Java-skrivbordsprogram',
 wrap('Darcula är ett Look and Feel för Java-skrivbordsprogram och programmeringsmiljöer av Konstantin Bulenkov. Det här paketet har endast testats med Look and Feel.')),
'etherape-data':('Grafisk nätverksövervakare (datafiler)',
 wrap('EtherApe är en grafisk nätverksövervakare med etherman som förebild. Det visar nätverksaktivitet grafiskt med aktiva värdar som cirklar av varierande storlek och trafiken mellan dem som linjer av varierande bredd.')+P+
 wrap('Det har lägen för länklagret, IP och TCP, färgkodad visning av protokoll samt stöd för Ethernet-, FDDI-, Token Ring-, ISDN-, PPP- och SLIP-enheter. Det kan filtrera trafiken som visas och läsa trafik både från en fil och direkt från nätverket.')+P+
 wrap('Det här paketet innehåller datafilerna för etherape.')),
'git-credential-oauth':('Git-autentiseringshjälpare för GitHub och andra kodvärdar med OAuth',
 wrap('En autentiseringshjälpare för Git som autentiserar mot GitHub, GitLab, BitBucket och andra kodvärdar med OAuth. Första gången du pushar öppnar hjälparen ett webbläsarfönster för autentisering. Efterföljande pushar inom cachens tidsgräns kräver ingen interaktion.')),
'gnome-pkg-tools':('Verktyg för Debians GNOME-paketeringsgrupp',
 wrap('Det här paketet innehåller några användbara verktyg med dokumentation för Debians GNOME-paketeringsgrupp.')),
'ikiwiki':('Wikikompilator',
 wrap('Ikiwiki omvandlar en katalog full av wikisidor till HTML-sidor som är lämpliga att publicera på en webbplats. Till skillnad från många wikier har ikiwiki ingen egen särskild metod för att lagra sidhistorik, utan använder ett versionshanteringssystem som Subversion eller Git.')+P+
 wrap('Ikiwiki implementerar alla andra vanliga wikifunktioner, däribland webbaserad sidredigering, användarregistrering och inloggning, en RecentChanges-sida, bakåtlänkar, sökning, diskussionssidor, taggar, smart sammanslagning och konfliktlösning samt sidlåsning.')+P+
 wrap('Ikiwiki stöder också generering av nyhetsflöden (RSS och Atom) och bloggning. Det tillhandahåller ett insticksmodulssystem som gör att många andra funktioner kan läggas till. Vissa insticksmoduler har ytterligare beroenden som finns bland paketets Recommends och Suggests.')),
'kdesvn':('Subversion-klient med nära KDE-integrering',
 wrap('KDESvn är en grafisk klient för versionshanteringssystemet Subversion (svn).')+P+
 wrap('Utöver vanliga och avancerade svn-operationer har det nära integrering med KDE och kan bäddas in i andra KDE-program som Konqueror via KDE:s komponentteknik KParts.')),
'ldap-account-manager':('Webbgränssnitt för att hantera konton i en LDAP-katalog',
 wrap('LDAP Account Manager (LAM) körs på en befintlig webbserver. Det hanterar användar-, grupp- och värdkonton. För närvarande stöder LAM följande kontotyper: Samba 3/4, Unix, Kolab, adressboksposter, NIS-e-postalias och MAC-adresser. Det finns en integrerad LDAP-webbläsare för åtkomst till råa LDAP-attribut. Du kan använda mallar för att skapa konton och använda flera konfigurationsprofiler. Kontoinformation kan exporteras som en PDF-fil. Det ingår också ett skript som hanterar kvoter och hemkataloger.')),
}
