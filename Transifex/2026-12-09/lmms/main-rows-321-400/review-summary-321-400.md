# LMMS Transifex: radgranskning 321–400

- Datum: 2026-12-09
- Resurs: `o:lmms:p:lmms:r:lmms`
- Radgranskade: 80/80. Källtext, svensk översättning, LMMS-komponent och källkodsposition har kontrollerats.
- Ändrade i Transifex: 3 (`DC Offset Removal` → `Ta bort DC-förskjutning`; `Filter 1 type` → `Filtertyp 1`; `Filter 2 type` → `Filtertyp 2`). Alla tre ändringar lästes tillbaka från API:t.
- Transifex granskningsflaggor: 0/80. API-kontot kan skriva översättningar men kan inte sätta `reviewed` eller `proofread`.
- Tomma måltexter: 0. Låsta poster i denna körning: 0.

## Verktyg och QA

- `msgfmt --check`: godkänd.
- `l10n-lint`: 80 poster; 0 fel och 0 varningar. En informationsnotis för `2x Moog` som oförändrad produkt-/filterbeteckning.
- `svlang svengelska`: inga flaggade anglicismer.
- `svlang skrivregler`: inga skrivregelfel.
- Platshållarkontroll: 0 avvikelser.
- Swedish TM: exakta källtextträffar för 3/80. Full jämförelse finns i `main-tm-exact-matches-321-400.json`.
- Hunspell flaggade ett antal produktnamn, algoritmbeteckningar och audiofacktermer (`LMMS`, `LFO`, `Moog`, `Tripole`, `csg`, `czpg`, `envelop`, m.fl.); dessa kontrollerades manuellt. Inga nya ord lades till utan separat språkbelägg.
- LMMS-manualens Dual Filter-avsnitt beskriver `MIX` som en blandningskontroll mellan filterutgångar; `Mix` behålls som etablerad kort kontrollrubrik. `Notch` är en filtertyp och översätts därför `Bandspärr`. `Tripole` behålls som egennamn på filtertypen.
- Swedish TM: matchningsrapport genererad före TMX-export. Kontrollera rapporten innan termen återanvänds i annan komponent.
- Termbanken hade fyra felaktiga poster som rättats och exporter synkroniserats: `DC Offset Removal → Ta bort DC-förskjutning`, `Filter 1 type → Filtertyp 1`, `Filter 2 type → Filtertyp 2`, och stavfelet `Band-pass czpg → Bandpass czpg`.

## Underlag

- `main-rows-321-400-review.json`: beslut och motivering för varje rad.
- `main-rows-321-400-reviewed.sv.po`: granskad PO-kopia.
- `main-rows-321-400-api-receipt.json` och `main-rows-321-400-readback.json`: skrivkvittot och 80/80 verifierad API-avläsning.
- `sv-transifex-lmms-rows-321-400.tmx`: 80 kontextmärkta översättningsminnen.
- `dual-filter-manual.html`, `glossary.html`, `DualFilterControls.cpp`: lokala källkopior för kontextkontroll.

Terminologiverktyget uppdaterades i commit `eb2e0df` på `yeager/swedish-foss-terminology/main`; granskningsloggen innehåller även LMMS-specifika förklaringar för tvetydiga termer.

Huvudresursen omfattar 3 048 poster. Med raderna 1–400 manuellt genomgångna återstår 2 648.
