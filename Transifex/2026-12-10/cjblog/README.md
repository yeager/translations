# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn är radgranskad: 48 av 48 strängar; 22 översättningar rättades eller lades till. “Administration Language” har 256 av 469 rader radgranskade, inklusive sju källidentiska återanvända rader. “Front-end Language” har 15 av 330 rader radgranskade.

Färsk API-status: 847 rader totalt, 371 tomma mål. Alla 319 granskade resursrader har exakt API-readback. Inga ytterligare ogranskade mål som uppdaterats av vårt konto hittades i dagens API-hämtning.

Källträffar i Swedish TM jämfördes för att undvika dubbelarbete; generiska träffar bedömdes i Joomla- och CjBlog-kontext. `Points` blir `Poäng` för användarkarma och `Badge` blir `utmärkelse` i den spelifierade funktionen. Förekomsten av `plugin` översätts till `insticksmodul`. Kontroller kördes med `msgfmt --check`, `l10n-lint`, `svlang skrivregler`, `svlang svengelska` och `hunspell-sv`. Hunspell flaggade bara produktnamn och tekniska ID-förkortningar efter HTML-markup rensats.

Källfelet `Bagde` i `COM_CJBLOG_BADGE_LABEL` är rapporterat till [shondalai/cjblog issue #25](https://github.com/shondalai/cjblog/issues/25). Granskade PO-block, radvisa JSON-kvitton och API-snapshot finns i denna katalog. Återstående 528 rader har ännu inte radgranskats; 371 av deras aktuella mål är tomma.
