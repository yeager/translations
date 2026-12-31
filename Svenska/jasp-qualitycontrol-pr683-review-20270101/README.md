# JASP Quality Control – svenska tillägg för PR 683

Jämförelsen gäller huvudgren d9a5b62eb743987079782e50f34188fa52bdb4dd och [PR 683](https://github.com/jasp-stats/jaspQualityControl/pull/683), revision 61e49a109479226c45341c2cbb407b07e4658191.

PR:n tillför 19 R-katalogposter, varav två har pluralformer, och tre unika Qt-texter som förekommer i fem kontexter. De svenska tilläggen har granskats mot källtexten, inklusive Box–Cox-formler, platshållare och kvalitetskontrollens facktermer. Detta är ett tillägg till kommande extraktion, inte en komplett svensk katalog.

## Kontroller

- msgfmt godkände katalogerna. R gav 23 korrekta gettext-uppslag inklusive pluralformer och sex sprintf-fall. Qt kompilerade och gav fem korrekta uppslag.
- l10n-lint rapporterade 0 fel och 0 varningar. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Kod och formler ger stavningsförslag. Gitleaks fann inga hemligheter.
- Bygg om med build-pr-review.py. Källsnapshots för jämförelsen finns i katalogroten och pr-extract.

## Status

Ingen uppladdning eller källkodsändring har gjorts. Resterande katalogposter har inte granskats i detta arbete. Fullständig JASP-körning har inte verifierats. Projektets genererade kataloger hanteras i det ordinarie översättningsflödet.
