"""Locally compared Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets

REVIEW = {
 'ruby-backports': ('Bakåtporteringar av nya funktioner för äldre Ruby-versioner',
  wrap('Det här Ruby-biblioteket innehåller viktiga bakåtporteringar som gör många av de användbara funktionerna i Ruby 1.8.7 till och med 2.0.0 tillgängliga i tidigare versioner.')+
  chr(10)+' .'+chr(10)+wrap('Funktionerna bakåtporteras med följande begränsningar:')+chr(10)+bullets([
   'De får inte bryta äldre kod', 'De ska kunna implementeras helt i Ruby utan C-tillägg', 'De måste klara RubySpec'])),
 'elpa-git-modes': ('Huvudlägen för redigering av Git-konfigurationsfiler',
  wrap('Det här paketet tillhandahåller flera huvudlägen för redigering av Git-konfigurationsfiler. Lägena är:')+chr(10)+bullets([
   'gitattributes-mode','gitconfig-mode','gitignore-mode'],'*')+
  chr(10)+' .'+chr(10)+wrap('Varje läge definieras i ett eget bibliotek med samma namn. Om du läser in `git-modes\' läses alla tre biblioteken in, men du kan också läsa in dem var för sig.')),
 'lksctp-tools': ('Kommandoradsverktyg för åtkomst till Linux-kärnans SCTP från användarrymden',
  wrap('SCTP (Stream Control Transmission Protocol) är ett tillförlitligt, meddelandeorienterat transportprotokoll med överbelastningskontroll, stöd för transparent flervägsanslutning och flera ordnade meddelandeströmmar. RFC 2960 definierar kärnprotokollet.')+
  chr(10)+' .'+chr(10)+wrap('Det här paketet ingår i LKSCTP-projektet och innehåller bibliotek och kommandoradsverktyg för att testa SCTP-funktioner:')+chr(10)+bullets([
   'checksctp: avgör om kärnan stöder SCTP','withsctp: kör befintliga TCP-program över SCTP',
   'sctp_darn: skicka och ta emot meddelanden via SCTP','sctp_test: kontrollera SCTP-funktioner från användarrymden'],'*')),
 'sunxi-tools': ('Verktyg för Allwinners sunxi ARM-processorer',
  wrap('Paketet innehåller olika verktyg för enheter med Allwinners sunxi-processorer (A10/A13/A20/A31 med flera). Verktygen kan bland annat:')+
  chr(10)+' .'+chr(10)+bullets([
   'Kommunicera med processorernas lågnivå-ROM för uppstart (även kallat FEL-läge)',
   'Starta via USB OTG-porten','Kompilera och dekompilera Allwinners binära maskinvarubeskrivningar (FEX-filer)',
   'Visa information om sunxi-uppstartshuvuden'])),
 'amarok-utils': ('Verktyg för mediespelaren Amarok',
  wrap('Paketet innehåller kommandoradsverktyg som vanligen används av mediespelaren Amarok men som också kan vara användbara på system utan Amarok. De är utformade för att vara resurssnåla och är inte beroende av KDE Frameworks.')+
  chr(10)+' .'+chr(10)+wrap('Paketet innehåller för närvarande följande verktyg:')+chr(10)+bullets([
   'amarokcollectionscanner: skannar ljudfiler, samlar information från filtaggar och skriver ut den i strukturerat XML-format',
   'amarok_afttagger: ett hjälpprogram som skriver eller tar bort anpassade taggar i mediefiler som krävs för inbäddad ”Amarok File Tracking”'])),
 'video-downloader': ('Hämta videor från webbplatser med ett lättanvänt gränssnitt',
  wrap('Det här är ett lättanvänt användargränssnitt baserat på yt-dlp. Det har följande funktioner:')+chr(10)+bullets([
   'Konvertera videor till MP3','Stöder lösenordsskyddade och privata videor','Hämta enskilda videor eller hela spellistor',
   'Väljer automatiskt videoformat efter dina kvalitetskrav'])+
  chr(10)+' .'+chr(10)+wrap('yt-dlp är ett kommandoradsprogram för att hämta videor från en mängd webbplatser som stöds.')),
 'libmodule-load-conditional-perl': ('Modul för att söka information om moduler',
  wrap('Module::Load::Conditional ger enkla sätt att fråga efter och vid behov läsa in moduler som installerats på systemet under körning. Det kan läsa in flera moduler eller ingen alls om någon av dem inte kan läsas in. Det hanterar också felkontroll och liknande.')),
 'thunar-vcs-plugin': ('Versionshanteringsinsticksmodul för filhanteraren Thunar',
  wrap('Integrerar Git och Subversion i filhanteraren Thunar. De aktuella funktionerna omfattar:')+chr(10)+bullets([
   'De flesta svn-åtgärderna: add, blame, checkout, cleanup, commit, copy, delete, export, import, lock, log, move, properties, relocate, resolved, revert, status, switch, unlock, update',
   'Subversion-information i filegenskapsdialogen',
   'Grundläggande Git-åtgärder: add, blame, branch, checkout, clean, clone, log, move, remove, status, switch, tag'],'*')),
}
_s, _l = REVIEW['elpa-git-modes']
REVIEW['elpa-git-modes'] = (_s, _l.replace(chr(10)+'  * gitattributes-mode', chr(10)+' .'+chr(10)+'  * gitattributes-mode'))
_s, _l = REVIEW['sunxi-tools']
REVIEW['sunxi-tools'] = (_s, _l.replace('även kallat', 'AKA'))
_s, _l = REVIEW['thunar-vcs-plugin']
REVIEW['thunar-vcs-plugin'] = ('VCS-insticksmodul för filhanteraren Thunar',
 _l.replace('log, move, remove, status, switch, tag', 'log, move, reset, stash, status'))
