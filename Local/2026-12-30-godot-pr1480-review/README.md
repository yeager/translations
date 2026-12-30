# Godot webbplats PR 1480 – svensk granskning

PR-huvudet 81dd497041d10969de5720b7cde4d6a1cad45297 jämfördes med master 72467e8783903a82b3154026cbc566b8c753af01. Samtliga 83 svenska värden motsvarar engelska nycklar. Engelskan är oförändrad på master. HTML-taggar och länkmål stämmer.

test-selector.cjs kör projektets JavaScript med en simulerad DOM och verifierar Svenska, befintliga språk och okända etiketter. Sidans språklista innehåller sv.

Msgfmt, l10n-lint och svlangs konsistenskontroll passerade. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Ingen ytterligare ändring bedömdes nödvändig. Fullständig Jekyll-byggning och visuell kontroll har inte körts lokalt.
