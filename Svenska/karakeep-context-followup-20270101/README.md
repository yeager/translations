# Karakeep – svensk kontextgranskning

Mot main 77ea55346c6da30bca38e0a4b66417fdf249efc3 har fem webb- och mobiltexter förtydligats. Introduktionen beskriver nu automatisk taggning och listor tydligare. Webben förtydligar också vad en app får göra med offlineåtkomst. changes.json redovisar ändringarna ovanpå föregående lokala förslag.

Hela förslaget finns under proposed/. review.patch tillämpades i kontroll mot en ren Git-indexkopia av main. Alla 2 458 nycklar och formatmarkörer kontrollerades och renderades med i18next. Msgfmt, l10n-lint, svlangs konsekvenskontroll och övriga språkverktyg kördes. Stavnings-, term- och minnesträffar behöver kontextuell bedömning.

Ingen PR eller extern kommentar skickades. Karakeeps bidragsregler kräver personlig testning och före/efter-bilder för gränssnittsändringar, samt iOS- och Android-testning för mobiländringar. Dessa tester har inte genomförts.
