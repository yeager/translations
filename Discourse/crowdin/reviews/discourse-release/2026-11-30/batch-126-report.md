# Discourse Core release: batch 126 — verktygsargument och AI-funktionsstatus

## Resultat

- 32 nya källsträngar i Core `release` hämtades och verifierades individuellt via Crowdin API; inga svenska förslag fanns. Samtliga laddades upp och exakt återlästes.
- UI-termerna för AI-/MCP-verktyg, funktionsargument, AI-funktioner och statuspar granskades rad för rad mot källkontexten. `Arguments` blir `Argument` i avsnittsrubriker och `verktygsargument` i hjälpetiketter; booleanvärdena är `Sant/Falskt`; statusen är `På/Av`.
- 74 råa TM-träffar reducerades till 12 unika källtermer och 21 unika käll/målpar. Alla granskades manuellt. Tvetydiga förslag som `Objekt` för `Feature` och `Agent` utan AI-prefix valdes bort i detta sammanhang. Se `batch-126-tm-decisions.json`. Swedish FOSS terminology stödjer bland annat `Sant`, `Falskt`, `Funktion`, `Modul` och `Verktyg`.
- Lint upptäckte ett extra avslutande skiljetecken i en toast; det togs bort före uppladdningen. `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska` och `svlang skrivregler` passerade. Platshållarna bevarades; inga markup- eller pluralformer förekom. Hunspell-undantag är dokumenterade i `batch-126-hunspell-exceptions.txt`.
- Crowdin QA efter batchen: inga flaggor på batchens 32 strängar. Inga godkännanden ändrades.

## Status efter batchen

Core `release`: 14 893/21 503 fraser översatta (Crowdins ordprogress visar 62 %); 6 339 godkända. QA: 14 026 passerade, 881 misslyckades totalt.

Källsnapshot, kontext, API-kontroller före uppladdning, ID-lista, TM-resultat och beslut, granskad PO, diff, format-/språkkontroller, kvitton och API-återläsning finns med prefixet `batch-126`.
