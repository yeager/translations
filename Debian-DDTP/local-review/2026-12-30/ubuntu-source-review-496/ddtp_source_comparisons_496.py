"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'sdkmanager':('Pakethanterare för Android SDK-paket',
 wrap('En direkt ersättning för sdkmanager från Android SDK, skriven i Python. Den implementerar exakt samma kommandorads-API som sdkmanager (https://developer.android.com/studio/command-line/sdkmanager). Den avviker bara från detta API om det kan göras med 100 % kompatibilitet.')+P+wrap('Projektet försöker också behålla samma utdata i terminalen så att det är kompatibelt med verktyg som läser av sdkmanagers utdata.')),
 'ueberzug':('Kommandoradsverktyg som ritar bilder i terminaler',
 wrap('Ueberzug är ett kommandoradsverktyg som ritar bilder i terminaler med hjälp av underfönster.')+P+wrap('Det har flera fördelar jämfört med w3mimgdisplay:')+P+bullets(['Inga kapplöpningsvillkor, eftersom ett nytt fönster skapas för att visa bilder.','Exponeringshändelser behandlas så att bilder ritas om när man byter arbetsyta.','Stöd för tmux (utom fönster med flera paneler).','Terminaler utan miljövariabeln WINDOWID stöds.','Tecken används som enhet för både position och storlek.','Inga minnesläckor (och obegränsad cache).'])),
 'wportuguese':('Ordlista för europeisk portugisiska',
 wrap('Det här paketet tillhandahåller filen /usr/share/dict/portuguese med en lista över portugisiska ord med europeisk stavning. Den hämtades från ordboken ispell.pt som utvecklades av informatikavdelningen vid Minhos universitet i Portugal.')),
 'dh-elpa':('Debian-hjälpverktyg för paketering av Emacs Lisp-tillägg',
 wrap('Det här paketet tillhandahåller ett hjälpverktyg för att paketera Emacs Lisp-tillägg på ett sätt som är kompatibelt med GNU Emacs paketarkiv ”elpa”.')),
 'icingadb-web':('Icinga DB Web för Icinga Web 2',
 wrap('Icinga DB Web för din övervakningsmiljö vidare. Med erfarenheterna från den grundläggande övervakningsmodulen erbjuder det en modern och strömlinjeformad design som ger en tydlig och kortfattad överblick över din övervakningsmiljö.')),
 'jruby':('100 % ren Java-implementation av Ruby',
 wrap('JRuby är en implementation av språket Ruby som använder JVM.')+P+wrap('Målet är att vara en komplett, korrekt och snabb implementation av Ruby som samtidigt tillhandahåller kraftfulla nya funktioner som samtidighet utan global tolklåsning, verklig parallellism och nära integrering med Java. Det gör det möjligt att använda Java-klasser i Ruby-program och bädda in JRuby i ett Java-program.')+P+wrap('JRuby kan användas som en snabbare version av Ruby, för att köra Ruby på JVM och komma åt kraftfulla JVM-bibliotek som väloptimerade samtidighetsprimitiver. Det kan också användas för att bädda in Ruby som skriptspråk i ditt Java-program, och på många andra sätt.')),
 'libaspell-dev':('Utvecklingsfiler för program med stöd för GNU Aspell',
 wrap('Det här paketet innehåller huvudfiler och statiska bibliotek för att utveckla program med stöd för stavningskontroll med Aspell.')+P+wrap('Du behöver det här paketet ENDAST (ONLY) om du planerar att bygga program som länkar mot Aspell-biblioteken. Du behöver inte installera paketet om du bara vill använda Aspell-programmet för att stavningskontrollera dokument.')),
 'libbctls-java':('Bouncy Castle-provider för JSSE och API för TLS/DTLS',
 wrap('Bouncy Castles Java-API:er för TLS och DTLS, inklusive en provider för JSSE.')),
}
