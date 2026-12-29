# Granskning med projektens verktyg

Nio ännu ej aktiverade komponenters källanpassade utkast från steg 468 granskades lokalt. Detta är granskningsunderlag. Ingen fullständig språkgranskning eller uppladdning av dessa nio komponenter har genomförts.

## Verktyg

- svlang 0.3.6 från svlang, revision 7d7eb1e, med skrivregler och svengelska.
- hunspell-sv, revision be3019c, med projektets sv_SE-ordlista.
- l10n-lint 1.23.37, revision e7d1e7a, på syntetiska PO-filer.
- swedish-tm, revision 5b2212b, med exakta engelska källtexter i TMX. Alternativ är förslag och kan ha annan kontext.
- swedish-foss-terminology, revision 9a907f8, med exakta källtextsträffar i termbanken. Antalet träffar finns i summary.json.
- msgfmt kontrollerade de syntetiska PO-filerna.

Resultat per komponent finns i utdatafilerna. Hunspell-utdata är okända ord, inte verifierade fel. Svlang och l10n-lint ger även träffar på kod, format, egennamn och facktermer. PO-konverteringen utesluter poster med tom källtext. Den är inte ett substitut för kontroll av originalformaten. Originalformatens kontroller behövs före import.

## Bedömda träffar

- Darktable har fått rättelsen ”visningsnamn” i inställningskontexten. Den korrigerade PO-filen finns i verified-fixes-473.
- YumaPlayers nio rapporterade escape-fel uppstod när Androids bokstavliga radbrytning jämfördes med verkliga radbrytningar i den syntetiska PO-filen. XML-utkastet behåller Android-formatet.
- Rotorflights rapporterade taggfel kommer från källtextens två öppningstaggar. Det svenska utkastet har en stängningstagg.

Weblates aktiveringsförsök nekades med HTTP 403. Aktivering kräver behörighet i respektive projekt. Utkasten behöver fortsatt kontextgranskning före publicering.
