"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'ruby-actionpack-xml-parser':('Tolk för XML-parametrar för Action Pack',
 wrap('Det här paketet implementerar tolkning av XML-parametrar för Action Pack, den HTTP-hanterande komponenten i Rails-ramverket. Koden bröts ut ur Rails kärna i utgåva 4.0.')),
'ruby-method-source':('Hämta källkoden för en metod som en Ruby-sträng',
 wrap("Verktyget `method_source` returnerar en metods källkod som en Ruby-sträng. Det returnerar också källkod för `Proc` och `Lambda`.")+P+
 wrap('Metodkommentarer kan också extraheras med metoden `comment`.')+P+
 wrap('Det är skrivet helt i Ruby utan C.')+'\n'+bullets(['Visst stöd för Ruby 1.8 finns nu.','Stöd för MRI, RBX, JRuby, REE'])+P+
 wrap('`method_source` tillhandahåller metoderna `source` och `comment` för klasserna `Method`, `UnboundMethod` och `Proc`.')),
'ruby-mysql2':('Enkelt och snabbt MySQL-bibliotek för Ruby',
 wrap('Det här är en API-modul som låter Ruby-program kommunicera med MySQL-databaser. Den installeras vanligen automatiskt som beroende till paket som tillhandahåller Ruby-program som behöver funktionen. Du behöver bara installera den direkt om du tänker skriva sådana program själv. Du kan föredra paketet ruby-mysql2 framför ruby-mysql eftersom prestandatester har visat att det är snabbare, det är icke-blockerande och stöder UTF-8-kodning av databaser.')),
'ruby-unicode-display-width':('Bestämmer visningsbredden för en sträng i fastbreddstecken i Ruby',
 wrap('När en sträng skrivs ut på skärmen motsvarar dess längd vanligtvis antalet teckenceller den upptar. Det finns dock kategorier av tecken som upptar 2 celler (full bredd) och andra som upptar 0. Biblioteket tillhandahåller funktioner liknande wcwidth() och wcswidth() i C för att bestämma visningsbredden för en sträng i fastbreddstecken.')),
'trezor':('Verktyg för kommunikation med Bitcoin-maskinvaruplånboken TREZOR',
 wrap('Oavsett hur oskyddad din dator eller internetanslutning är förblir dina mynt alltid säkra med TREZOR eftersom den aldrig exponerar dina privata nycklar. TREZOR är en isolerad miljö för offlinesignering av transaktioner och med hjälp av en liten skärm kan du visuellt verifiera transaktionernas innehåll.')+P+
 wrap('Det här paketet innehåller binärfilen trezorctl för kommunikation med en TREZOR-plånbok.')),
'blackbox-terminal':('Terminalemulatorn BlackBox',
 wrap('GTK-4-baserad terminal med förhållandevis liten resursförbrukning och vanliga funktioner.')+'\n'+bullets([
 'Teman (stöd för färgscheman kompatibla med Tilix)','Programteman baserade på terminalens färgschema','Genomskinlig bakgrund','Anpassade typsnitt och cellavstånd','Flikar','Huvudfält som kan visas eller döljas','Klicka för att öppna länkar','Stöd för att dra och släppa filer','Sixel (experimentellt)','Anpassningsbart användargränssnitt','Anpassningsbara kortkommandon'])+'\n'+wrap('Det här har inget samband med fönsterhanteraren Blackbox för X.')),
'btrfs-assistant':('Qt-verktyg med grafiskt gränssnitt (GUI) för Btrfs-filsystem',
 wrap('Btrfs Assistant är ett hanteringsverktyg med Qt GUI-gränssnitt som förenklar hanteringen av Btrfs-filsystem. De främsta funktionerna är:')+P+
 bullets(['En lättläst översikt över Btrfs-metadata','En enkel vy över underettor med eller utan ögonblicksbilder från Snapper/Timeshift','Köra och övervaka scrub- och balansåtgärder','Ta bort underettor med en knapptryckning','Ett hanteringsgränssnitt för Snapper med utökad återställningsfunktion','Ett gränssnitt för Btrfs-underhåll'],'*')),
'claws-mail-pgpinline':('PGP/inline-insticksmodul för Claws Mail',
 wrap('Den här insticksmodulen för Claws Mail verifierar signaturer för digitalt signerade meddelanden och dekrypterar krypterade meddelanden. Den krävs också för att skicka signerade och krypterade meddelanden med inline-metoden (föråldrad).')),
}
