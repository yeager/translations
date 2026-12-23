# beekeeper-qt — graphical-interface, svenska

Granskad och kompletterad 2026-12-23. [Komponent på Hosted Weblate](https://hosted.weblate.org/projects/beekeeper-qt/graphical-interface/sv/).

## Förkontroll

- Senaste release: `v1.3.6`, 2026-12-04; senaste commit `e3a376a8c70fdbd2432832c00143104f7068c254` samma datum. Projektet är aktivt och släppt inom 24 månader.
- Aktuell projektkomponentlista innehåller `graphical-interface` (Qt TS) och `glossary` (TBX). Gränssnittskomponenten var olåst. Projektets `translation_review=false`; komponenten ärver detta.
- Svenska före: 192/192 översatta (100 %), 0 fuzzy, 0 felkontroller.
- Weblate gav 404 för källspråkets fil-API. Den kompletta käll-TS-filen hämtades i stället från repo-grenen `master`, vars checkoutrevision matchar senaste commit. Komplett svensk fil hämtades en gång.

## Ändring

- 0 nya strängar. 1 befintlig sträng rättad: `CPU: %1%` → `CPU: %1 %`. Källkoden använder Qt `arg()` för ett procentvärde; mellanrum före procenttecken ger korrekt svensk typografi, medan `%1` och procenttecknet bevaras. Enheten lästes tillbaka från Weblate och matchar exakt.
- Samma som källan är avsiktligt kvar för CPU-procentmallens etikett, storleksvärden (`MiB`, `GiB`) och tekniska beteckningar (`UUID`, `STATUS`).
- Menyacceleratorer: `&File` → `&Arkiv` och `&Help` → `&Hjälp`. Målen `A` och `H` överlappar inte.

## Efter ändringen och validering

- Weblate efter: 192/192 översatta (100 %), 0 fuzzy, 0 felkontroller.
- `l10n-lint` utan `--gtk`, full TS och delta-TS: 0 fel och 0 varningar. Fullfilens informationsmeddelanden gäller oförändrade enhetsvärden och att en korrekt Markdown-betoning flyttats med den naturliga svenska ordföljden.
- Qt TS XML-parsning: godkänd; 192 nycklar i både källa och mål. Egna jämförelser för platshållare, HTML/Markdown-markup, URL:er, radbrytningar och pluralformer: 0 avvikelser.
- Hunspell `sv_SE`: 83 förekomster/39 unika okända former i hela filen, granskade och dokumenterade i `hunspell-exceptions.md`; ändrad sträng har 0 träffar.
- `svlang svengelska`, `svlang skrivregler` och konsekvenskontroll: inga problem.
- Projektets glossary-TBX har 0 termposter. Ingen TBX-termjämförelse var möjlig. Projektet har avstängt delad/workspace-TM; lokala Weblate- och GNOME-TMX-sökningar gav ingen exakt träff för CPU-mallen. Ingen osäker TM-träff användes.

## Arkiv

`en-source.ts`, `sv-original.ts`, `sv-reviewed.ts`, `delta-upload.ts`, `diff.patch`, API-förkontroll, enhetsläsning, före-/efterstatistik och verktygsrapporter finns i komponentkatalogen.
