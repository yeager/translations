"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'debmake':('Hjälpskript för att skapa Debians källkodspaket',
 wrap('Det här paketet hjälper dig att omvandla ett källkodspaket från uppströmsprojektet (eller innehåll från ett versionshanteringssystem (VCS)) till ett Debianpaket genom att lägga till filer som krävs för Debians källkodspaket. Den genererade filen debian/rules använder den nya syntaxen för kommandot dh från paketet debhelper (>=13~).')+P+wrap('Kommandot debmake kan utan alternativ, när det körs i uppströmsprojektets källkodsträd, generera filer som räcker för att skapa ett enda Debianbinärpaket med arch=any för lokalt bruk utan att ändra filerna. De genererade filerna bör redigeras så att de följer Debianpolicyn om paketet ska laddas upp till Debianarkivet. Med några ytterligare alternativ kan kommandot generera mallfiler för godtyckliga kombinationer av flerbinär- och flerarkitekturspaket med mera. Detta omfattar att skapa rules-filen för -dbg-paketet och control-filen för flerarkitekturbibliotekspaketet.')+P+wrap('Kommandot debmake söker också igenom källkodsfilerna efter upphovsrätts- och licenstexter för att underlätta skapandet av en korrekt DEP-5-kompatibel debian/copyright-fil.')),
'elpa-org-contrib':('Ytterligare Emacs Lisp-bibliotek för Org-mode',
 wrap('Det här paketet tillhandahåller de Emacs Lisp-bibliotek som ingick i Org-modes katalog contrib/ före utgåvan Org-9.5. Dessa användarbidragna tillägg integrerar främst Org-mode med andra verktyg, både i och utanför Emacs. Här finns också några tillägg till Org-modes kärnfunktioner.')+P+wrap('Dessa filer levererades tidigare med Org-mode men paketeras nu separat. De underhålls inte av uppströmsprojektet. När en ny underhållare hittas för något av biblioteken flyttas det antingen till huvudprojektet Org-mode eller till ett nytt paket.')),
'fasd':('Produktivitetsverktyg för kommandoraden',
 wrap('Fasd (uttalas ungefär som "fast") är ett produktivitetsverktyg för kommandoraden. Fasd ger snabb åtkomst till filer och kataloger för POSIX-skal. Det är inspirerat av verktyg som autojump, z och v. Fasd håller reda på filer och kataloger som du har använt så att du snabbt kan hänvisa till dem på kommandoraden.')+P+wrap('Namnet fasd kommer från de föreslagna standardaliasen f(filer), a(filer/kataloger), s(visa/sök/välj), d(kataloger).')),
'fonts-smc-chilanka':('Malayalam-typsnittet Chilanka',
 wrap('Det här paketet tillhandahåller typsnittet Chilanka för malayalamskriften som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.')),
'hunspell-ca':('Katalanska ordböcker för hunspell',
 wrap('Det här är den katalanska ordboken för stavningskontrollen hunspell som för närvarande används i LibreOffice och Mozillas stavningskontroll.')+P+wrap('Paketet innehåller både varianten för Katalonien och den för Valencia.')),
'ibus-m17n':('m17n-motor för IBus',
 wrap('IBus-m17n är en inmatningsmotor för flera språk som bygger på IBus.')+P+wrap('IBus-m17n gör det möjligt för IBus att mata in många icke-latinska tecken från tangentbordet med hjälp av biblioteket libm17n.')),
'iwgtk':('Lättviktigt grafiskt gränssnitt till iwd',
 wrap('Ger funktioner som liknar dem i iwctl.')+P+wrap('Funktionerna omfattar att visa och ansluta till tillgängliga nätverk, hantera kända nätverk, konfigurera nya nätverk via WPS eller Wi-Fi Easy Connect samt en indikatorikon i systembrickan som visar anslutningsstatus och signalstyrka.')),
'libdata-guid-perl':('Globalt unika identifierare',
 wrap('Data::GUID tillhandahåller ett enkelt gränssnitt för att skapa och använda globalt unika identifierare.')),
}
