# Mutonelit-vakter, bärsärkar och främmande arter

25 tomma strängar granskades mot källtext och svenska X-COM-termer, skickades in via API och verifierades med readback. Blocket täcker mutonelit-vakter, artnamn och pansaranalys, bärsärkarmutoner samt en obduktionstext för spottande Chryssalid.

Kontroller: `msgfmt` 25 översatta meddelanden; `l10n-lint --language sv --terminology` utan problem; `svlang svengelska` och skrivregler utan träffar. Hunspell kördes med `sv_SE`; träffarna är egennamn och projektets specialtermer/sammansättningar.

Efter blocket visade Transifex 1 228 ifyllda och 457 tomma av totalt 1 685.
