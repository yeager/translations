"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'libxml-filter-buffertext-perl':('Perl-modul för att samla alla tecken i en enda händelse',
 wrap('Modulen XML::Filter::BufferText är ett mycket enkelt filter. En vanlig källa till bekymmer och programmeringsfel är att XML-tolkar inte måste tillhandahålla teckenhändelser i ett enda stycke. De kan göra det men måste inte, och de flesta gör det inte. Det här filtret utför den enkla men ofta upprepade uppgiften att samla alla tecken i en enda händelse.')),
'msitools':('Verktyg för att bearbeta Windows Installer-filer',
 wrap('msitools innehåller ett antal program för att skapa, undersöka och extrahera Windows Installer-filer (.msi).')+P+
 wrap('Följande verktyg ingår:')+'\n'+bullets(['msiinfo: undersöker MSI-paket','msibuild: bygger MSI-paket','msidiff: jämför innehållet i två MSI-paket','msidump: dumpar råa MSI-tabeller och ströminnehåll','msiextract: extraherar filer som ingår i MSI-paket'])),
'multiwatch':('Förgrenar och övervakar flera instanser av ett program',
 wrap('multiwatch skapar flera processinstanser av ett program och håller dem igång.')+P+
 wrap('Det är gjort för att användas med spawn-fcgi så att alla processer delar samma FastCGI-uttag. Webbservern behöver då inte startas om när antalet processer ökas eller minskas. Det är också enklare att konfigurera än flera instanser som övervakas av daemontools eller runit.')),
'opa-basic-tools':('Verktyg för att hantera ett Omni-Path Architecture-nät',
 wrap('Det här paketet innehåller grundläggande verktyg för hantering av ett Intel(R) Omni-Path Architecture-nät.')),
'opa-fastfabric':('Hanteringsnodsverktyg för ett Omni-Path Architecture-nät',
 wrap('Det här paketet innehåller verktyg för hantering av ett Intel(R) Omni-Path Architecture-nät på en hanteringsnod.')),
'python3-astlib':('Allmänna Python 3-verktyg för astronomi',
 wrap('astLib är en uppsättning Python 3-moduler som tillhandahåller verktyg för forskande astronomer. Det kan användas för astronomiska diagram, viss statistik, vanliga beräkningar, koordinatomvandlingar och bearbetning av FITS-bilder med information om världens koordinatsystem (WCS) via PyWCSTools, ett enkelt omslag för WCSTools av Jessica Mink. PyWCSTools distribueras och utvecklas som en del av astLib.')),
'python3-orderly-set':('Innehåller flera implementationer av ordnade mängder',
 wrap('Den här implementationen bevarar ordningen i alla mängdoperationer utom mängddifferenser. Därför kan den beräkna mängddifferenser mycket snabbare än andra implementationer. Den är dock fortfarande 2 gånger långsammare än Pythons inbyggda mängdtyp.')),
'python3-zombie-telnetlib':('Kopia av telnetlib som tagits bort från Pythons standardbibliotek',
 wrap("Python 3.13 tog bort ett stort antal så kallade dead battery-bibliotek från standardbiblioteket. Kod som importerar dessa bibliotek fungerar därför inte längre i Python 3.13.")+P+
 wrap('Det här är en oförändrad kopia av det borttagna telnetlib.')+P+
 wrap('https://peps.python.org/pep-0594/#deprecated-modules')),
}
