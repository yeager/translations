# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn är radgranskad: 48 av 48 strängar; 22 översättningar rättades eller lades till. “Administration Language” har 302 av 469 rader radgranskade, inklusive sju källidentiska återanvända rader. “Front-end Language” har 15 av 330 rader radgranskade.

Färsk API-status: 847 rader totalt, 327 tomma mål. Alla 365 radgranskade översättningar har exakt API-readback. Inga ändrade mål utanför granskningskvittot hittades jämfört med föregående live-snapshot. 482 rader är ännu inte radgranskade; 327 av dem har tomma mål.

Swedish TM jämfördes; två exakta träffar (Birthday → Födelsedag och Location → Plats) överensstämmer med de granskade översättningarna. Termbanken granskades kontextuellt: `Points` blir `Poäng` för användarkarma och `Badge` blir `utmärkelse` i CjBlogs spelifiering. `Toolbar` översätts med `verktygsfält`. Kvalitetskontrollerna `msgfmt --check`, `l10n-lint`, `svlang skrivregler`, `svlang svengelska` och `hunspell-sv` kördes. lint gav 0 fel och 0 varningar; Hunspell flaggade endast produktnamnet CjBlog.

Källfelet `Bagde` i `COM_CJBLOG_BADGE_LABEL` är rapporterat i [issue #25](https://github.com/shondalai/cjblog/issues/25). Stavfelen `orignal` och `displated` i engelska källsträngar är rapporterade i [issue #26](https://github.com/shondalai/cjblog/issues/26). Granskade PO-block, radvisa JSON-kvitton och kvalitetsresultat finns i denna katalog.
