# Kartbiomer och civila yrkesroller

25 poster granskades och skrevs in via Transifex API; alla lästes tillbaka. Blocket täcker tre kartbiomer, yrkes- och civilpersonstitlar samt de norra och södra delarna av Stilla havet. Identiska könsvarianter fick samma svenska titel.

Kontroller: `msgfmt` 25 översatta meddelanden; `l10n-lint --language sv --terminology` utan problem (undantog källans inledande citat/indrag och ellipser); svengelska och skrivregler utan träffar. Hunspell kördes med `sv_SE`; enda träffen var det korrekta sammansatta kartnamnet ”Tundraslätt”.

Efter blocket visade live-API:t 1 356 ifyllda och 329 tomma av totalt 1 685.
