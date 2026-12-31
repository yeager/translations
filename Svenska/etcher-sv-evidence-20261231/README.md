# Etcher – svensk lokalisering

[PR 4692](https://github.com/balena-io/etcher/pull/4692) förbereddes på bas 3a3102c06f94fec04475baa7c0501fbc7527fc51 och uppdaterades till 7635b49beaefeac6181d17ae9b1221eb8b6014ab.

Den svenska katalogen innehåller 122 nycklar med matchande interpoleringsvariabler. Språket registreras i i18next. Den svenska macOS-dialogfilen tas med i paketeringen. Den tidigare ändringen av CI-arbetsflödet ingår inte längre.

Msgfmt och l10n-lint passerade utan fel eller varningar. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd. Kontrollskriptet verifierade nycklar och platshållare. Fullständig applikationsbyggnad och macOS-dialog kördes inte lokalt. Det tidigare Flowzone-felet gällde händelsetypen pull_request_target.
