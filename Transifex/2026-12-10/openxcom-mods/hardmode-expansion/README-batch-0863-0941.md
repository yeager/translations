# Medaljer och utomjordiska basuppdrag

25 poster granskades mot källtext och skrevs in via Transifex API. Alla mål verifierades med readback. Blocket omfattar medaljtexter och benämningar på utomjordiska uppdrag och baser.

Kontroller efter rättning: `msgfmt` 25 översatta meddelanden; `l10n-lint --language sv --terminology` utan problem (undantog källans inledande citat/indrag och ellipser); svengelska och skrivregler utan träffar. Dubbla blanksteg i strängarna normaliserades. Två längre citat återgavs kortfattat och märktes ”fritt efter”. Hunspell kördes med `sv_SE`; kvarvarande träffar är egennamn och etablerade speltermer.

Efter blocket visade live-API:t 1 306 ifyllda och 379 tomma av totalt 1 685.
