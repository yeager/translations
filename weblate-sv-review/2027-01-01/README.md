# Svensk Weblate-granskning

Varje komprimerad JSONL-fil innehåller en rad per hämtad svensk enhet. Kontroller: svlang, l10n-lint, hunspell-sv, swedish-tm (exakta kandidater) och swedish-foss-terminology (exakta termträffar). Verktygsträffar är förslag och kan vara falska positiva. `review_kind: automated` betyder att raden ännu inte är fullständigt språkgranskad. `change.status: verified` anger ändringar som återlästs från Weblate. Se `summary.json` för täckning och komponenter som inte kunde hämtas.

Läs med `gzip -dc PROJECT.jsonl.gz`. Källtext, måltext och identifierare avser hämtningstillfället. Inga maskinförslag är automatiskt godkända.
