# JabRef — svensk Crowdin-granskning

Datum: 2026-12-05 · Projekt 294858 · språk `sv-SE`.

## Utfört

- Hämtade projektets engelska källfiler och aktuella svenska properties-filer lokalt före granskning.
- Granskade gränssnitt, PDF/XMP-metadata, importformat, filhantering, bibliotek och statusmeddelanden mot källtext och UI-kontext.
- Skickade och API-verifierade **427 förslag** i den samlade granskningen. Senaste omgången innehöll TM-träffar med tydlig svensk majoritet samt 44 manuellt översatta strängar om BibTeX-strängar, metadata, PDF-import, tidskriftsinformation och filhantering.
- Kontrollerade Crowdin QA, `l10n-lint`, `hunspell -d sv_SE`, svensk TM och FOSS-terminologi. Variabler, källans symboler och faktiska radbrytningar bevarades.
- Crowdin QA flaggade främst BibTeX-/DOI-/Grobid-namn och JabRef-termer som möjliga stavfel. De bedömdes som avsedda produkt- och tekniktermer.

## Aktuell status

- Crowdin-projektfilerna innehåller 6 033 källsträngar. Aktuell XLIFF-export har 2 220 enheter: 1 598 `final` och 622 `translated`. API-avläsningen visar 3 813 källsträngar utan svenskt förslag.
- `l10n-lint`: 2 fel och 19 varningar. Felen gäller äldre godkända LaTeX-beskrivningar med felaktiga `\superscript{}`-uttryck. Korrigeringsförslag finns, men Crowdin nekade godkännandet med HTTP 403.
- De nya manuella batcharna klarade l10n-lint utan fel eller varningar; förslagen kan behöva godkännas av projektets korrekturläsare.

## Arkiv

Lokala käll- och språkfiler, XLIFF före/efter, Crowdin Cloud API-avläsningar, samtliga batchar, QA, lint och manifest finns i samma katalog.
