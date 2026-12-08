# LMMS — svensk radgranskning 611–660

Samtliga 50 poster granskades i ordning mot engelska källtexter, befintlig svenska och UI-kontext. 26 måltexter ändrades i huvudintervallet. För konsekvens uppdaterades också 23 motsvarande GUI-etiketter och hinttexter. Det blev 49 olika strängar. Fyra VCF-etiketter förfinades i en terminologiuppföljning, så API:t fick 53 skrivoperationer totalt.

Exempel: `Kvistmix` → `Andel direkt klubbljud`; `Takter` → `Svävningar`; `Glas` → `Glasharmonika`; `Enhetlig takt` → `Enhetlig stav`. VCF-termerna följer efter kontroll mot yeager/swedish-foss-terminology det granskade LMMS-valet `VCF-konturmod.` och dess ljudkonturterminologi. Övriga tekniska betydelser stämdes av mot LMMS- och STK-källkod.

## Verktyg och kontroller

- Swedish TM: 16 TMX-korpusar sökta; ingen LMMS-specifik korpus hittades. Generiska träffar utan rätt ljudkontext användes inte över källkodens betydelse.
- Swedish FOSS terminology: exakta VCF-poster och ljudkonturtermer kontrollerade; slutliga VCF-formuleringar följer `kontur`-terminologin.
- `l10n-lint`: 49 poster, 0 fel, 0 varningar och inga informationsnotiser.
- `msgfmt --check`: ändrings-PO 49/49; fullständig svensk snapshot 3 048/3 048.
- `svlang` naturlighet: 49/49 med 10/10; skrivregler: inga fynd; anglicismer: inga fynd.
- Platshållare: 0 avvikelser. Hunspell-sv:s utökade ordbok flaggade tio tekniska sammansättningar/facktermer. Alla kontrollerades manuellt mot källkoden och behölls.

Ändringarna skickades till Transifex efter fullhämtning och konfliktkontroll. Efter terminologiuppföljningen lästes hela resursen tillbaka igen: 3 048 poster, 49/49 slutvärden exakta, 0 oväntade översättningsskillnader och 0 granskningsflaggor ändrade. Plattformen visar fortsatt `reviewed=false` för de uppdaterade strängarna; manuell granskning och Transifex-granskningsflagga hålls åtskilda.

Mellan den första fullhämtningen och den färska uppladdningskontrollen hade 14 strängar utanför detta batchintervall ändrats i livekatalogen. De skrevs inte över av batchen; de aktuella livevärdena finns med i den avslutande fullständiga PO-snapshoten.

Källor, radbeslut och fullständiga artefakter finns i `main-rows-611-660-source-review.md`, `main-rows-611-660-review-ledger.json`, ändrings-POn och `main-rows-611-660-full-current.sv.po`. PO-snapshoten jämfördes radvis mot hela API-avläsningen.
