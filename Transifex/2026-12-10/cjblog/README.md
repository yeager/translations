# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn är radgranskad: 48 av 48 strängar; 22 översättningar rättades eller lades till. “Administration Language” har 211 av 469 rader radgranskade, inklusive återanvända dubbletter som kontrollerats enskilt. “Front-end Language” har 15 av 330 rader radgranskade, främst matchande källrader som Transifex återanvände.

Färsk API-status: 847 rader totalt, 412 tomma mål. Alla 274 granskade resursrader har exakt API-readback. Inga ännu ogranskade mål som uppdaterats av vårt konto hittades i dagens API-hämtning.

Källträffar i Swedish TM jämfördes för att undvika dubbelarbete; generiska träffar bedömdes i Joomla- och CjBlog-kontext. `Points` blir `Poäng` för användarkarma och `Badge` blir `utmärkelse` i den spelifierade funktionen. Kontroller kördes med `msgfmt --check`, `l10n-lint`, `svlang skrivregler`, `svlang svengelska` och `hunspell-sv`. Endast egennamnet `CjBlog`, tekniska förkortningen `SEF-URL:er` och HTML-markup flaggades av Hunspell.

Källfelet `Bagde` i `COM_CJBLOG_BADGE_LABEL` är rapporterat till [shondalai/cjblog issue #25](https://github.com/shondalai/cjblog/issues/25). Granskade PO-block, radvisa JSON-kvitton och API-snapshot finns i denna katalog. Återstående 573 projekt­rader återstår att granska; 412 av deras aktuella mål är tomma.
