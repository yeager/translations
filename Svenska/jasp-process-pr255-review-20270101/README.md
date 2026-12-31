# JASP Process – svenska tillägg för PR 255

Jämförelsen gäller huvudgren 081b9eb508525f3c7889a03323bd9518cdd62e7b och [PR 255](https://github.com/jasp-stats/jaspProcess/pull/255), revision ccccf3b228ae6789fd40b69da66edb769677c7bc.

Två nya unika Qt-texter har granskats. Metodnamnet Benjamini–Yekutieli behålls och valideringsmeddelandet förklarar att variabeln redan är vald. PR:n ändrar inga R-katalognycklar.

## Kontroller
- msgfmt och Qt lrelease godkände katalogen. Båda Qt-uppslagen gav förväntad text.
- L10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd.
- Gitleaks fann inga hemligheter.
- Bygg om med build-pr-review.py.

## Status

Detta är tillägg för PR:n. Övriga katalogposter har inte granskats här. Ingen uppladdning eller källkodsändring har gjorts. Fullständig körning i JASP har inte verifierats.
