"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'ruby-iniparse':('Bibliotek för att tolka INI-dokument',
 wrap('IniParse är ett bibliotek skrivet helt i Ruby för att tolka konfigurations- och datafiler i INI-format. Det bevarar originaldokumentets struktur, inklusive blanktecken och kommentarer.')),
'ruby-mixlib-archive':('Enkelt gränssnitt till olika arkivformat',
 wrap('Det här paketet tillhandahåller ett enkelt gränssnitt till olika arkivformat.')+P+
 wrap('För närvarande stöds bara okomprimerade och gzip-komprimerade TAR-filer.')),
'ruby-sprockets':('System för paketering av resurser baserat på Rack',
 wrap('Sprockets är ett Rack-baserat system för paketering av resurser som sammanfogar och tillhandahåller JavaScript, CoffeeScript, CSS, LESS, Sass och SCSS.')),
'ruby-syslog-logger':('Förbättrad ersättare för Logger som loggar till syslog',
 wrap('Logger::Syslog är en ersättare för Logger som loggar till syslog. Den kan nästan användas som en direkt ersättare, med några förbehåll. Lägg till Logger::Syslog i din produktionsmiljö för Rails för att samla loggar från flera datorer.')+P+
 wrap('Just denna Logger::Syslog förbättrar originalet genom att korrekt mappa Rails loggallvarlighetsgrader till motsvarande grader i syslog. Den lägger också till möjligheten att välja en annan syslog-facilitet än ”user”.')),
'since':('Motsvarighet till tail(1) som sparar och använder tillstånd',
 wrap('since är en motsvarighet till tail(1) som kommer ihåg hur mycket av en fil du har sett och bara visar det nya nästa gång du tittar på filen. Det passar utmärkt för loggfiler, eftersom det bara visar vad som tillkommit sedan det senast kördes.')),
'wbulgarian':('Bulgariska ord för /usr/share/dict',
 wrap('Det här paketet innehåller en alfabetisk lista över bulgariska ord i filen /usr/share/dict/bulgarian. Listan kan användas av stavningskontroller och av program som look(1).')),
'xcas':('Datoralgebrasystem, konsol och grafisk räknare',
 wrap('Giac är ett datoralgebrasystem som följer utvecklingen av CAS för HP-räknare. Det har snabba implementationer av algoritmer för polynomoperationer och ett kompatibilitetsläge för Maple eller Mupad CAS samt TI-räknare.')+P+
 wrap('Det här paketet innehåller Giacs användarprogram xcas, icas och pgiac samt programmet cas_help som ger användarorienterad hjälp.')),
'alsa-scarlett-gui':('Gtk4-gränssnitt (GUI) för ALSA-reglagen för Focusrite Scarlett/Clarett',
 wrap('Det här paketet innehåller ett Gtk4-gränssnitt (GUI) för de ALSA-reglage som kärndrivrutinen för Focusrite Scarlett/Clarett exponerar.')),
'aspell-ar':('Arabisk ordlista för aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för arabiska i aspells stavningskontroll.')),
'aspell-tl':('Tagalogordlista för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för tagalog i GNU Aspells stavningskontroll.')),
'elpa-auto-complete':('Intelligent tillägg för automatisk komplettering i GNU Emacs',
 wrap('Auto Complete Mode är ett intelligent tillägg för automatisk komplettering i GNU Emacs. Det utökar Emacs standardgränssnitt för komplettering och tillhandahåller en miljö som låter användarna koncentrera sig mer på sitt eget arbete.')),
'elpa-yasnippet-snippets':('Andrea Crottis officiella YASnippet-kodavsnitt',
 wrap('YASnippet (Yet Another Snippet extension for Emacs) är ett mallsystem för Emacs. Det låter dig skriva en förkortning och automatiskt expandera den till funktionsmallar.')+P+
 wrap('Mallar ingår för följande programspråk: Bash, C, C++, C#, Clojure, D, Dart, Emacs Lisp (och andra Lisp-varianter), Erlang, Fortran, Go, Groovy, Haskell, Hy, Java, Javascript, JSX, Kotlin, Lua, NASM, nesC, Perl, PHP, Python, OCaml, Racket, Ruby, Rust, Scala, sh, SQL, Tuareg, TypeRex med flera.')+P+
 wrap('Mallar ingår också för följande språk för Markdown, märkning, serialisering eller typsättning: BibTeX, CSS, HTML, LaTeX, Markdown, Org, Protobuf, RST/reST, Typescript, YAML med flera.')+P+
 wrap('Det stöder också ANTLR, Bazel, CMake, Chef, Dix, FAUST, Makefiles, NSIS, NED, Octave, Terraform, udev-mode, web-mode med flera.')+P+
 wrap('Det här paketet innehåller de officiella kodavsnitten från uppströmsprojektet.')),
}
