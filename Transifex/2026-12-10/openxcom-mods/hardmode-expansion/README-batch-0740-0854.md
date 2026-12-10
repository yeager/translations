# Forskningsfartyg och medaljbeskrivningar

25 poster granskades och skrevs in via Transifex API. Alla mål lästes tillbaka. En beskrivning som innehöll låttext (`STR_MEDAL_ALLMISSIONS_UFOPEDIA`) togs inte med i vår batch; en senare liveinventering visade att en annan översättare redan hade fyllt den.

Kontroller efter korrigeringar: `msgfmt` 25 översatta meddelanden; `l10n-lint` utan problem efter att informationsvarningar för källans inledande citattecken/indrag undantagits; svengelska och skrivregler utan träffar. Dubbla blanksteg i tolv citerade strängar och en onödig slutpunkt rättades i Transifex och lästes tillbaka. Hunspell kördes med `sv_SE`; träffarna är egennamn och projekttermer.

Efter blocket visade live-API:t 1 279 ifyllda och 406 tomma poster av totalt 1 685.
