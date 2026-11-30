# Discourse Core `release` — batch 066

Granskad 2026-11-30 mot Crowdin projekt 4, gren 244, fil 248. Aktuella källtexter, sammanhang och svenska översättningar hämtades via API. Alla 35 kandidater var fortfarande oöversatta och källtexten oförändrad.

## Resultat

- 35 svenska förslag för ämnesfilter skickades in och lästes tillbaka med exakt måltext.
- Filens 2 310 godkännanden var oförändrade. Inget förslag godkändes.
- Core `release` gick från 13 118 till 13 153 av 21 503 översatta fraser; 6 339 godkända före och efter. Ord: 78 379 → 78 586 av 145 569. QA: 590 → 594 misslyckade kontroller.

## Terminologi och kvalitet

Discourse-termer verifierades live mot Crowdin: `Pinned` förekommer som `Fäst`/`fästa`, `Watching` → `Bevakar`, `Tracking` → `Följer`, `Muted` → `Tystad`, `Normal` → `Normal`, `Watching First Post` → `Bevakar första inlägget`, och `All hot topics` → `Alla heta ämnen`. `swedish-tm` gav inga exakta källträffar. `Hot score` återges som ”poäng för heta ämnen” för att anknyta till Discourse-termen ”heta ämnen”.

`msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, svensk Hunspell och kontroll av tre likadana bokstäver passerade. Hunspell och Crowdin QA flaggade `gillningar`; termen är befintlig och används konsekvent på svenska i Discourse. Efterkontrollen visade även 35 identiska målfraser som förekommer i andra strängar. De granskades i respektive kontext och lämnades som förslag utan godkännande.

## Underlag

Aktuella källor/översättningar, granskad PO/POT, diff, TM- och terminologikontroll, QA-resultat, verktygsresultat, API-kvitton och progress finns i samma katalog. Progress efter batchen finns även i `original/batches/discourse-release-current-20261130/`.
