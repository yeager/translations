# JASP Desktop – svenska för PR 6531

Underlaget omfattar de två nya kompletta R-meddelandena i [PR 6531](https://github.com/jasp-stats/jasp-desktop/pull/6531), vid huvudrevision 7cd6048ac144dc1e06a72e794955aed47f8e7c4d. Källändringen finns i source.diff.

catalog.po är ett fristående förslag. De nya nycklarna behöver först extraheras till projektets ordinarie kataloger genom normal regenerering. Ingen Weblate-uppladdning har gjorts.

## Kontroller
- Msgfmt och native R gettextf passerade för båda meddelandena, inklusive svenska tecken och positionsargument.
- L10n-lint gav noll fel och varningar. Svlang och Hunspell gav inga träffar.
- FOSS-termbanken gav sex källtermträffar för bedömning. Inget exakt källtextmatch hittades i 15 svenska översättningsminnen.
- En fullständig Desktop-byggnad har inte körts. En annan diagnostik i samma fil, för ogiltiga datasetval, är fortfarande uppdelad över flera R-argument och ligger utanför denna PR:s två nya nycklar.
