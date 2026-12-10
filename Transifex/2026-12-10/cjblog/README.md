# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn är radgranskad: 48 av 48 strängar; 22 översättningar rättades eller lades till. Resursen “Administration Language” har hittills 161 av 469 rader radgranskade i tre block plus sju återanvända dubbletter. “Front-end Language” har ytterligare 7 återanvända rader granskade.

Färsk API-status: 847 rader totalt, varav 470 mål ännu är tomma. Alla 216 granskade rader matchar sina API-readbacks exakt.

Källträffar i Swedish TM jämfördes för att undvika dubbelarbete; generiska träffar bedömdes i Joomla- och CjBlog-kontext. `Points` blir `Poäng` för användarkarma och `Badge` blir `utmärkelse` i den spelifierade funktionen. Kontroller kördes med `msgfmt --check`, `l10n-lint`, `svlang skrivregler`, `svlang svengelska` och `hunspell-sv`. Endast egennamnet `CjBlog`, tekniska förkortningen `SEF-URL:er` och HTML-markup flaggades av Hunspell.

Källfelet `Bagde` i `COM_CJBLOG_BADGE_LABEL` är rapporterat till [shondalai/cjblog issue #25](https://github.com/shondalai/cjblog/issues/25). Granskade PO-block, radvisa JSON-kvitton och API-snapshot finns i denna katalog. Återstående 631 projekt­rader och 470 tomma mål återstår att granska eller komplettera.
