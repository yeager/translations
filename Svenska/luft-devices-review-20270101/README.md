# Luft – svenska enhetsinställningar

11 poster radgranskades mot aktuell engelsk källa och sparades i Babblebird. API-återläsningen visade 11 matchande måltexter, oförändrade källor och status translated utan stale. Formellt godkännande och införande i huvudgrenen är inte verifierade.

inventory.json bevarar ursprungsläget. translations.txt och build.py bygger changes.json och catalog.po med kontroll av Fluent-syntax och variabler. verify.py läser tillbaka tjänstens värden.

Msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. L10n-lint gav 0 fel och 0 varningar. Term- och stavningsförslag behöver bedömas i sammanhanget.
