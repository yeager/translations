# Dawarich – svensk radgranskning, del 4

Poster 700–899 har jämförts med engelskan. Totalt är 1 010 av 4 886 strängpar markerade som kontextgranskade i ledger.jsonl, inklusive tidigare integritetsgranskning.

13 formuleringar ändrades. changes.tsv redovisar ändringarna. swedish-localization.patch innehåller den samlade lokala leveransen mot dev 6473705a4a38d82a216b20874826ab489aa78990.

## Kvarstående kodfråga

För controllers.settings.users.user_registration_has_been_status skickar update_registration_settings i app/controllers/settings/users_controller.rb in de engelska värdena enabled eller disabled som %{status}. Svenskan kan därför visa engelska ord i meddelandet. Detta kräver en ändring av anropet eller separata lokaliserade meddelanden. Frågan är dokumenterad för uppföljning före leverans.

Strukturkontrollen gav 15 filer, 4 886 strängar och noll avvikelser. Msgfmt och l10n-lint passerade utan fel eller varningar för ändringarna. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes som stöd.

Hela katalogen är ännu inte manuellt granskad. Rails-gränssnittet har inte körts och ingen PR har skickats.
