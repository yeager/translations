# JASP Distributions – svenska tillägg för PR 309

Jämförelsen gäller huvudgren 903eb0eeef0cb1863c7620eab6f3e5572407263b och [PR 309](https://github.com/jasp-stats/jaspDistributions/pull/309), revision f77392743caf8a8ba526967f6742b02528a37653.

Sex nya R-poster och 44 nya unika Qt-texter har översatts och granskats. Texterna omfattar fördelningsnamn, parametrar för den inverterade variabeln samt noter om approximation och varians. Två äldre R-poster försvinner i PR:n. Detta är tillägg för PR:n och täcker inte hela modulens katalog.

## Kontroller
- msgfmt godkände katalogerna. R gav sex korrekta gettext-uppslag och fyra sprintf-fall. Qt kompilerade och gav 44 korrekta uppslag.
- l10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Kod och förkortningar kan ge stavningsförslag.
- Gitleaks fann inga hemligheter.
- Bygg om med build-pr-review.py. Källsnapshots finns i katalogroten och pr-extract.

## Status

Ingen uppladdning eller källkodsändring har gjorts. Resterande katalogposter har inte granskats här. Fullständig körning i JASP har inte verifierats.
