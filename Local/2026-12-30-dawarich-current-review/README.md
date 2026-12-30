# Dawarich – svensk uppföljning

Källrevisionen på dev är 6473705a4a38d82a216b20874826ab489aa78990. Sju formuleringar i huvudkatalogen har granskats och rättats. Bland annat förtydligas gränsen för API-anrop, kontoradering och dygnsindelning i olika tidszoner.

main-followup.patch gäller efter det tidigare integrationsunderlaget i further-l10n/work-20261227/dawarich/integration/. sv.yml är den uppdaterade huvudkatalogen. changes.tsv redovisar källtext och ändringar.

YAML och platshållare kontrollerades. Patchen applicerades i en separat katalog och jämfördes byte för byte. msgfmt och l10n-lint passerade. Svlang, Hunspell, svenska TMX-minnen och FOSS-terminologibanken användes som stöd. Träffar i minnet är granskningsförslag.

Detta är en lokal uppföljning. Hela katalogen har inte genomgått en ny oberoende språkgranskning. Rails och webbläsargränssnittet har inte körts. Ingen PR har skickats.
