# Hunspell-SV-undantag — batch 208

Hunspell kördes med ordlistan `sv_SE` på de 20 granskade svenska strängarna. Flaggade ord har kontrollerats manuellt och är giltiga i sammanhanget:

- `A8`, `ABGR8` och `AEXP`: tekniska pixelformats-/dataidentifierare; de ska stå oförändrade.
- `ANSI-escape-sekvenser`: vedertagen teknisk term för ANSI escape sequences.
- `ASCII-konst`: konsekvent svensk term i GNOME:s översättningsminne.
- `ritytan`, `ritytan.` och `ritytor`: etablerad GIMP-översättning av *drawable*; plural och böjning följer samma term. Punkten i `ritytan.` är interpunktion, inte en del av ordet.

Ingen automatisk rättning gjordes. DocBook-taggar och attribut undantogs från stavningskontrollen.
