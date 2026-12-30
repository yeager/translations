"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'notmuch-mutt':('Trådbaserad e-postindexering, sökning och taggning (Mutt-gränssnitt)',
 wrap('notmuch-mutt integrerar e-postklienten Mutt med indexeringsverktyget Notmuch.')+P+
 wrap('notmuch-mutt erbjuder två huvudsakliga integrationsfunktioner. Den första är att interaktivt ange en sökfråga och sedan gå till en ny Maildir som endast innehåller sökresultaten. Den andra är att återskapa trådar vid behov med utgångspunkt i det markerade meddelandet.')),
'pymacs':('Gränssnitt mellan Emacs Lisp och Python',
 wrap('Pymacs är ett kraftfullt verktyg som, när det väl startats från Emacs, möjliggör kommunikation åt båda hållen mellan Emacs Lisp och Python. Pymacs är inriktat på Python som utökningsspråk för Emacs och denna asymmetri återspeglas i vissa designval. I Emacs Lisp-kod kan man läsa in och använda Python-moduler. Python-funktioner kan själva använda Emacs-tjänster och hantera Emacs Lisp-objekt som lagras i Emacs Lisp-utrymmet.')),
'python3-btrfs':('Python-modul för att undersöka ett monterat Btrfs-filsystem',
 wrap('Modulens främsta mål är att kunna undersöka de interna delarna av ett monterat, aktivt filsystem för utbildningsändamål.')+P+
 wrap('Ett andra mål är att göra det enklare att automatisera administrationsuppgifter och skriva övervakningsskript genom att programmässigt komma åt den information som behövs, i stället för att behöva lägga mycket tid på att tolka läsbar utdata från andra Btrfs-verktyg.')),
'python3-license-expression':('Litet bibliotek för att hantera licensuttryck',
 wrap('Kan tolka, jämföra, förenkla och normalisera licensuttryck, exempelvis SPDX-licensuttryck, med hjälp av boolesk logik, såsom ”GPL-2.0 or later WITH Classpath Exception AND MIT”')),
'python3-watchfiles':('Enkel, modern och snabb filövervakning i Python',
 wrap('Enkel, modern och snabb filövervakning och kodomladdning i Python. Underliggande aviseringar från filsystemet hanteras av Rust-biblioteket Notify.')+P+
 wrap('Det här paketet är en efterföljare till ett tidigare projekt som hette ”watchgod”.')),
'qt5-style-kvantum':('Kvantum qt5-stilmotor (övergångspaket)',
 wrap('Det här är ett tomt qt5-style-övergångspaket för övergång till qt-style-kvantum. Det kan tas bort utan problem.')),
'ruby-jwt':('Implementering av JSON Web Token i Ruby',
 wrap('En JSON Web Token (JWT) är ett kompakt tokenformat avsett för miljöer med begränsat utrymme, såsom HTTP-auktoriseringshuvuden och URI-frågeparametrar, och används för att representera påståenden som överförs mellan två parter. Påståendena i en JWT kodas som ett JSON-objekt som signeras digitalt.')+P+
 wrap("JWT-specifikationen stöder flera algoritmer för kryptografisk signering. Biblioteket stöder för närvarande HMAC (HS256, HS384, HS512) och RSA (RS256, RS256, RS512). Osignerade JWT:er i klartext stöds också.")),
'ruby-scanf':('Implementation av C-funktionen scanf',
 wrap('scanf är en implementation av C-funktionen scanf(3), anpassad efter behov för kompatibilitet med Ruby.')+P+
 wrap('Metoderna som tillhandahålls är String#scanf, IO#scanf och Kernel#scanf. Kernel#scanf är ett omslag kring STDIN.scanf. IO#scanf kan användas på alla IO-strömmar, inklusive filhandtag och socklar. scanf kan anropas med eller utan ett block.')),
}
