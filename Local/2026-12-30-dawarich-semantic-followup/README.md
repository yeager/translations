# Dawarich – svensk språkgranskning

Sju texter i reseinställningar, platsarkivering och geostaket har bearbetats. Bland annat används nu ”Till” konsekvent för periodens slut, historik används för resor och HTTP-huvudet namnges tydligt.

followup.patch tillämpas efter integration.patch i Dawarich-underlaget från revision 9865dc2c1585c28388715c9af895fe00c652897b. Patchen applicerades i en separat katalog och resultatet jämfördes med proposed/. YAML och platshållare kontrollerades. Msgfmt och l10n-lint passerade utan fel. Svlang, hunspell-sv, svensk FOSS-terminologi och 15 svenska TMX-minnen användes som stöd.

Ändringarna är lokala och har inte skickats till upstream. Rails-gränssnittet har inte körts och hela katalogen har inte genomgått en ny manuell språkgranskning.
