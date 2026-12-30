"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
import textwrap
P='\n .\n'
def item(text):
 return textwrap.fill(text,79,initial_indent='  * ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
REVIEW={
'libhtml-stripscripts-parser-perl':('Modul för att filtrera bort skript ur HTML',
 wrap('HTML::StripScripts::Parser är en Perl-modul som tillhandahåller ett enkelt gränssnitt till HTML::StripScripts och använder HTML::Parser för att tolka HTML. Se HTML::Parser (se libhtml-parser-perl) för information om hur du anpassar hur rå HTML tolkas till taggar och HTML::StripScripts (se libhtml-stripscripts-perl) för information om hur du anpassar hur taggarna filtreras.')),
'libimage-base-bundle-perl':('Samling moduler för att läsa, spara och skapa XPM- och XBM-bilder',
 wrap('En uppsättning Perl-moduler för att läsa, spara och skapa XPM- och XBM-bilder. Innehåller följande moduler:')+P+
 '  Image::Base\n  Image::Xpm\n  Image::Xbm'+P+
 wrap('Behövs av Image::Info för att tolka XPM- och XBM-filer.')),
'libmoosex-types-uri-perl':('Paket med URI-relaterade typer och typomvandlingar för Moose',
 wrap('MooseX::Types::URI tillhandahåller Moose-typer för arbete med URI:er.')+P+
 wrap('Det har något mer intuitiva typer än URI-klasserna på grund av implementationsdetaljer, så typerna bör vara mer förlåtande när anktypning fungerar ändå, exempelvis när URI::WithBase inte ärver från URI.')),
'libpod-coverage-perl':('Kontroll av hur fullständig dokumentationen för Perl-moduler är',
 wrap('POD::Coverage tillhandahåller en mekanism för att avgöra om dokumentationen i POD för en viss modul är fullständig. Det kontrollerar funktion för funktion och är användbart för att hitta luckor i moduldokumentationen.')),
'libresample1-dev':('Bibliotek för omsampling av ljud i realtid, utvecklingsfiler',
 wrap('Ett bibliotek för konvertering av ljudsamplingsfrekvens i realtid som erbjuder flera användbara funktioner jämfört med resample-1.7, som det bygger på:')+'\n'+
 '\n'.join(item(x) for x in [
 'Mer portabelt (källkoden innehåller ett autoconf-skript och en Visual C++-projektfil, och paketeringen lägger till ett CMake-skript med stöd för delade bibliotek).',
 'Minnesbaserat (behöver inte läsa eller skriva externa filer).',
 'Beräkningar med flyttal (inte fixpunkt).',
 'Snabbare och mer exakta resultat (filtertabellen har utökats med en faktor 32).',
 'Stöder varierande omsamplingsförhållande (data kan bearbetas i små delar).',
 'Kan enkelt tillämpas på valfritt antal samtidiga datakanaler.',
 'LGPL-licensierat (libsamplerate, ett GPL-licensierat alternativ, anses av libresamples författare vara tekniskt överlägset).'])+P+
 wrap('Det här paketet innehåller utvecklingsheaderfilerna och de statiska biblioteken för resample.')),
'libtext-recordparser-perl':('Modul för att tolka postorienterade data i en textfil',
 wrap('Text::RecordParser är en Perl-modul som extraherar postorienterade data från godtyckliga textfiler. Det vanligaste exemplet har poster som skiljs åt av radbrytningar och fält som avgränsas av kommatecken eller tabbar. Modulen syftar till att tillhandahålla ett enhetligt gränssnitt för att bearbeta en godtycklig följd av poster i en fil, oavsett hur de avgränsas. Data kan sedan extraheras med arrayer eller hashar.')),
'mptcpd-plugins':('Insticksmoduler för demonen Multipath TCP',
 wrap('Paketet med insticksmoduler för Multipath TCP-demonen är en samling insticksmoduler för mptcpd, en förkortning av Multipath TCP Daemon. Modulerna kan användas för sökvägshantering för Multipath TCP i användarrymden.')+P+
 wrap('Demonen kommunicerar med Linux-kärnan via en generell Netlink-anslutning för att följa information per anslutning, exempelvis tillgängliga fjärradresser och nätverksgränssnitt, begära nya MPTCP-underflöden och hantera begäranden om underflöden. Insticksmoduler kan reagera på händelser och begäranden om sökvägshantering för att skapa underflöden, annonsera adresser med mera.')),
'neochat':('Matrix-klient för datorer och mobila enheter från KDE',
 wrap('Ett chattprogram för Matrix, ett decentraliserat kommunikationsprotokoll, skapat av KDE-gemenskapen. Det låter dig skicka textmeddelanden, videor och ljudfiler till familj, kollegor och vänner med Matrix-protokollet.')+P+
 wrap('Det har ett elegant och responsivt användargränssnitt som automatiskt anpassar sig smidigt till alla skärmstorlekar. Det fungerar på både datorer och mobila enheter.')),
}
