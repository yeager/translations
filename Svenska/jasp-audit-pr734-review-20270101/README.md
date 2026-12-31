# JASP Audit – svenska tillägg för PR 734

Jämförelsen gäller huvudgren d45327ee588b7cdd88164b1e18a2ffd32030380e och [PR 734](https://github.com/jasp-stats/jaspAudit/pull/734), revision d65b130cb8e56889e6c7cacbd2aaa0e916e2879e.

13 nya R-poster har översatts och granskats. De omfattar intervalltexter och slutsatser om revisionsprovtagning, väsentlighet och precision. Sju äldre poster försvinner i PR:n. Inga nya unika Qt-texter tillkommer.

## Kontroller
- msgfmt godkände katalogen. R gav 13 korrekta gettext-uppslag och sex sprintf-fall.
- L10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd.
- Gitleaks fann inga hemligheter.
- Bygg om med build-pr-review.py. Källsnapshots finns i katalogroten och pr-extract.

## Status

Detta är svenska tillägg för PR:n. Övriga katalogposter har inte granskats här. Ingen uppladdning eller källkodsändring har gjorts och fullständig körning i JASP har inte verifierats.
