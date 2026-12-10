# CjBlog svensk översättning

Granskningsunderlag för Transifex-projektet CjBlog. Administrationsmenyn är radgranskad: 48 av 48 strängar; 22 översättningar rättades eller lades till. “Administration Language” har 396 av 469 rader radgranskade, inklusive sju källidentiska återanvända rader. “Front-end Language” har 17 av 330 rader radgranskade.

Färsk API-status: 847 rader totalt, 241 tomma mål. Alla 461 radgranskade översättningar har exakt API-readback. Inga ändrade mål utanför granskningskvittot hittades jämfört med föregående live-snapshot. 386 rader är ännu inte radgranskade; 241 av dem har tomma mål.

Swedish TM jämfördes; exakta träffar granskades mot sammanhanget. Termbanken granskades kontextuellt: `Points` blir `Poäng` för användarkarma och `Badge` blir `utmärkelse` i CjBlogs spelifiering. `Toolbar` översätts med `verktygsfält`, `Hits` med `visningar` i artikelstatistik, `thumbnail` med `miniatyrbild` och `plugin` med `insticksmodul`. Kvalitetskontrollerna `msgfmt --check`, `l10n-lint`, `svlang skrivregler`, `svlang svengelska` och `hunspell-sv` kördes. Batch 006 och 007 gav 0 lintfel och 0 lintvarningar; endast produktnamnen CjBlog och EasyProfile flaggades av Hunspell i batch 007.

Källfelet `Bagde` i `COM_CJBLOG_BADGE_LABEL` är rapporterat i [issue #25](https://github.com/shondalai/cjblog/issues/25). Stavfelen `orignal` och `displated` i engelska källsträngar är rapporterade i [issue #26](https://github.com/shondalai/cjblog/issues/26). Granskade PO-block, radvisa JSON-kvitton och kvalitetsresultat finns i denna katalog.
