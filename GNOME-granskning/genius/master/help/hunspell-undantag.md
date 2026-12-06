# Hunspell-undantag — Genius hjälp

Kontrollerat 2026-12-06 med systemets svenska Hunspell-ordlista (`hunspell -d sv_SE -l`). Följande fynd från ändrade texter i batcherna 1 och 2 granskades i sitt sammanhang:

- `COPYING-DOCS`: filnamn i källan.
- `DOCUMENTATION`, `FREE`, `GFDL`, `GNU Free Documentation License`, `LICENSE`: officiellt licensnamn eller förkortning; behålls på engelska.
- `GMP-biblioteket`: egennamnet GMP i en svensk teknisk sammansättning.
- `GUI-versionen`: vedertagen teknisk förkortning i en svensk sammansättning.
- `STEM-områden`: teknisk ämnesförkortning som behålls på engelska.
- `framsidestexter`: korrekt svensk sammansättning för licensens “Front-Cover Texts”; saknas i den installerade ordlistan.

Markup-etiketter, URL:er och tekniska identifierare kontrollerades separat.
- `gnome-genius`: kommandonamn som måste bevaras exakt.
- `load`: Genius/GEL-kommandonamn; identifieraren översätts inte.
- `titellist`: korrekt svensk term i GNOME:s ordlista; saknas i den installerade ordlistan.

I batcherna 3 och 4 gav Hunspell inga okända ord efter att tekniska identifierare, kod och filnamnsplatshållare uteslutits från ordkontrollen. I batch 5 dokumenterades tre korrekta Genius-termer ovan.
