"""Locally compared Popcon-prioritized descriptions."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'btrfs-compsize': ('Beräkna kompressionsförhållandet för filer på btrfs',
  wrap('Compsize tar en lista med filer på ett btrfs-filsystem, går rekursivt igenom kataloger och mäter använda kompressionstyper och det effektiva kompressionsförhållandet.')+
  P+wrap('På grund av delvis använda extenter å ena sidan och flera reflänkar till en extent å andra sidan kan definitionen av använt utrymme vara svår att intuitivt förstå. Programmet ger svar på olika nivåer:')+N+bullets([
   'Block på disken','Okomprimerade extenter','Skenbara filstorlekar (utan hål)'],'*')),
 'dovecot-fts-xapian': ('Fulltextsökning för Dovecot med Xapian',
  wrap('Projektet ger ett enkelt och okomplicerat sätt att konfigurera fulltextsökning (FTS) för Dovecot genom att bygga på arbetet från Xapian.org-teamet.')+
  P+wrap('Jämfört med Dovecots egna FTS-insticksmoduler är fts-xapian:')+N+bullets([
   'Enklare än fts_solr','Friare än fts_dovecot','Försett med en mer aktiv bakände än fts_lucene'],'*')),
 'libdata-printer-perl': ('Färglagd, lättläst utskrift av Perl-datastrukturer och objekt',
  wrap('Data::Printer är ett verktyg som visar Perl-variabler och objekt på skärmen, formaterade för att en människa ska kunna granska dem.')+
  P+wrap('Många använder Data::Dumper för detta, trots att det främst utformades för att omvandla datastrukturer till strängar som kan evalueras tillbaka till datastrukturer. Det saknar därför de visuella ledtrådar, den extra information och de filtreringsmöjligheter som Data::Printer erbjuder:')+N+bullets([
   'Rimliga standardinställningar','Stort stöd för anpassning','Färgad utmatning som standard',
   'Lättläst utmatning med arrayindex och anpassade avskiljare',
   'Fullständig objektutskrift med metoder, arv och interna delar',
   'Visar extra information som kontaminerade data och svaga referenser',
   'Enkelt att skapa filter för objekt och reguljära strukturer',
   'Kan läsa in inställningar från en .dataprinter-fil'],'*')),
 'php-random-compat': ('Polyfill för random_bytes() och random_int() från PHP 7 i PHP 5.x',
  wrap('random_compat tillhandahåller enkla gränssnitt för kryptografiskt säkra slumptalsgeneratorer som lades till i PHP 7.0.0:')+N+bullets([
   'random_bytes(int) genererar ett godtyckligt antal slumpmässiga byte',
   'random_int(int, int) returnerar ett slumptal mellan två angivna värden, inklusive gränserna'],'*')),
 'elpa-nginx-mode': ('Huvudläge för redigering av nginx-konfigurationer',
  wrap('Det här är ett enkelt läge för redigering av Nginx-konfigurationer. Läget aktiveras automatiskt för:')+N+bullets([
   'Filer med namnet nginx.conf','Filer som slutar på .conf i en nginx-katalog'],'*')),
 'ding': ('Grafiskt program för ordboksuppslagning i Unix (Tk)',
  wrap('Det här är ”Ding”')+N+bullets([
   'Ett program för ordboksuppslagning i Unix','DIctionary Nice Grep',
   'Ett Tk-baserat gränssnitt till [ae]grep, (hun|a|i)spell, dict med flera',
   'Ding {n} :: thing'],'*')+
  P+wrap('Paketet behöver agrep(1) eller egrep(1) som bakände. agrep är att föredra eftersom det stöder feltolerant sökning.')+
  P+wrap('Du måste installera en ordlista för översättning med ett ord eller en fras på två språk per rad, med någon typ av avskiljare mellan dem. Dings standardkonfiguration använder den tysk-engelska ordboken i paketet trans-de-en, men du kan använda andra översättningsordlistor med en post per rad.')),
 'elpa-matlab-mode': ('Integration mellan MATLAB och Emacs',
  wrap('Stödfilerna för MATLAB och Emacs innehåller följande funktioner:')+N+
  '  - matlab-ts-mode, matlab-mode: huvudlägen i Emacs för redigering av MATLAB-program'+N+
  '    - Syntaxfärgning'+N+'    - Smart indragning'+N+
  '    - Smart automatisk radbrytning för kommentarer och kod'+N+
  '    - Kodnavigering'+N+'    - Stöd för kodavsnitt'+N+
  '  - matlab-shell: kör MATLAB inuti Emacs'+N+
  '    - Syntaxfärgning'+N+'    - Beständig kommandohistorik'+N+
  '    - Kommando­komplettering'.replace(chr(173),'')+N+
  '    - Kör kod från matlab-mode i matlab-shell'+N+
  '    - GUD-stöd för felsökning av programfiler'+N+
  '    - Stöd för fjärrsessioner med MATLAB'+N+
  '  - mlint-mode'+N+'    - Använd mlint för att identifiera och markera varningar och fel från mlint'+N+
  '    - Rätta automatiskt vissa vanliga fel'+N+
  '    - Markering av variabler i nästlade funktioner'+N+
  '  - Kodmallar'+N+'  - Integration med Org-mode'+N+
  '  - tlc-mode för redigering av Target Language Compiler-filer (.tlc)'),
 'amule-utils': ('Verktyg för aMule (kommandoradsversion)',
  wrap('Paketet innehåller en uppsättning kommandoradsverktyg för aMule, klienten för eD2k-nätverket:')+N+bullets([
   'ed2k: hanterar ed2k://-länkar och köar dem i aMule',
   'cas: visar innehållet i din onlinesignatur för aMule',
   'alcc: beräknar ed2k://-länkar för angivna indatafiler',
   'amulecmd: textbaserad klient för att styra aMule eller aMule-demonen'],'*')+
  P+wrap('Vissa av verktygen finns i grafiska versioner i paketet amule-utils-gui.')),
 'elpa-pip-requirements': ('Huvudläge för redigering av pip-kravfiler',
  wrap('Paketet tillhandahåller ett huvudläge i Emacs för redigering av pip-kravfiler med följande funktioner:')+N+bullets([
   'Syntaxfärgning','Kommentarer som kan växlas av och på','Automatisk komplettering av paketnamn från PyPI'],'*')),
 'ruby-excon': ('Ruby-bibliotek för snabba beständiga HTTP(S)-anslutningar',
  wrap('Ruby-bibliotek för att skapa snabba, beständiga HTTP(S)-anslutningar med stöd för:')+N+bullets([
   'GET/POST/PUT/DELETE/HEAD/TRACE/OPTIONS/CONNECT via HTTP/1.1',
   'HTTPS (SSL)-anslutningar','Proxy- och keep-alive-anslutningar','Flertrådning och strömmande hämtning'],'*')),
}
for _name in ('dovecot-fts-xapian','libdata-printer-perl','amule-utils','elpa-pip-requirements'):
 _s, _l = REVIEW[_name]
 _l = _l.replace(N+'  * ', P+'  * ', 1)
 REVIEW[_name] = (_s, _l)
_s, _l = REVIEW['libdata-printer-perl']
REVIEW['libdata-printer-perl'] = (_s, _l.replace('de visuella ledtrådar', 'de visuella ledtrådarna'))
_s, _l = REVIEW['elpa-matlab-mode']
REVIEW['elpa-matlab-mode'] = (_s, _l.replace('huvudlägen i Emacs för redigering av MATLAB-program','huvudlägen i Emacs för MATLAB-program'))
_s, _l = REVIEW['libdata-printer-perl']
REVIEW['libdata-printer-perl'] = (_s, _l.replace('Det saknar därför', 'Därför saknar det').replace('den extra information', 'extra information'))
