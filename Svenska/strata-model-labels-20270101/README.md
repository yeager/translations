# Strata – svenska modellbeskrivningar

Fyra värden i appens svenska katalog rättades på PR 10838. Kodningsbeskrivningen skiljer nu kodning från andra uppgifter, modellnamnet Coder bevaras, exempellänken använder example.com och uppgifterna om svarstid och tanketoken har begriplig svenska.

Ändringen publicerades på PR-grenen. publication.json och verification.json redovisar commit och återläsning av hela katalogen. Endast fyra värden ändrades. PR:n är fortfarande öppen.

Msgfmt, l10n-lint, svlang, skrivregler, svengelska, hunspell-sv, svenska översättningsminnen och Swedish FOSS Terminology kördes. L10n-lint gav 0 fel och 0 varningar. Kontrollerna avser de fyra ändrade värdena. Hela applikationen byggdes inte om för denna textändring.
