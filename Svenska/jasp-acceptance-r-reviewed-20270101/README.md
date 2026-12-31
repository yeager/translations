# JASP Acceptance Sampling – svensk R-katalog

252 svenska R-strängar har språkgranskats mot den extraherade engelska katalogen. R-kodens litteraler kontrollerades också mot den officiella extraktionen.

## Kontroller
- GNU gettext/msgfmt och 252 uppslag i R godkända.
- 48 formateringsfall med R sprintf godkända.
- l10n-lint: 0 fel, 1 varning. Varningen gäller HTML-citat.
- svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Träffar för facktermer, HTML och platshållare kräver mänsklig bedömning.

## Status
Endast R-katalogen ingår. Qt/QML-katalogen återstår att översätta och granska. Ingen uppladdning till Weblate eller ändring av JASP:s källkod har gjorts. Fullständig körning i JASP har inte verifierats.

Katalogen kan byggas om med build-r.py från reviewed-r.tsv och layout-sv.json. Testskripten förutsätter den lokala R-installationen och verktygen som anges i skripten.
