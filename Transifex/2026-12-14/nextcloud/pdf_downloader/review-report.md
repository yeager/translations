# Nextcloud PDF Downloader – svensk radgranskning

- Resurs: `o:nextcloud:p:nextcloud:r:pdf_downloader`.
- 239/239 rader och 242 pluralformer har individuella granskningsbeslut. 58 måltexter korrigerades och verifierades mot Transifex API.
- Terminologin har förenklats till etablerade svenska uttryck: uppackning av arkiv, mapp, hämtning och bakgrundsjobb. Felaktiga/otydliga formuleringar i säkerhetsvarningar och konverteringsbeskrivningar rättades. Typsnittsprovet ersattes med ett pangram som täcker svenska alfabetets 29 bokstäver.
- Färsk API-avstämning: 0 tomma mål och 0 ID-, käll- eller målskillnader. Alla 242 former matchar kanonisk Nextcloud-TMX; 0 TMX-saknade eller avvikande former.
- `msgfmt --check --check-format` passerade. Platshållarkontroll: 0 avvikelser. svlang `skrivregler` och `svengelska`: 0 problem. Hunspell flaggade bara produktnamn, kod-/platshållartermer och specialiserade sammansättningar.
- `l10n-lint` gav 0 fel och sex varningar/info: filändelseplatshållarens punkt, tre korrekta identiska svenska pluralformer av `program`, relativ tidsangivelse utan kolon samt naturlig slutpunkt på en fullständig mening. svlang gav 3,5 i naturlighet och flaggade långa kontextuella inställningsförklaringar; de har kortats och delats upp. Verktyget flaggar även ”identifiera” som anglicism trots att ordet är etablerat svenska.
- PDF Downloader 1.2.7 uppdaterades 2025-07-05 i [Nextcloud App Store](https://apps.nextcloud.com/apps/pdf_downloader/releases), inom 24-månadersvillkoret.
- Reviewerflaggor ändrades inte; kontot saknar behörigheten.
- Slutavstämning: `final-reconciliation.json`.
