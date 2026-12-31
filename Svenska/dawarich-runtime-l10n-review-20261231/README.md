# Dawarich – kontroll av JavaScript-översättningar

PR 4212 kontrollerades vid commit 2aa94fbbab0772fdd03d3a9e72bfbbd9839c40c0. Den riktiga i18n.js kördes i Node med simulerat dokument och språk sv. Svenska värden fanns för samtliga 627 engelska nycklar i de kontrollerade grupperna. 711 uppslag, inklusive pluralfall, gav inga fel eller oersatta parametrar. Se check.mjs och result.json.

Fixture innehåller språkdata från PR-commitens en.yml och sv.yml. Ingen webbläsare eller full Rails-app kördes. Testet täcker inte alla gränssnittsflöden.

Msgfmt, l10n-lint, svlang, Hunspell, svensk termbank och svenskt översättningsminne kördes på testmaterialet. L10n-lint gav 0 fel och 0 varningar.

PR:en var öppen och sammanfogningsbar men krävde granskning. GitHub rapporterade ingen check-run för committen. CodeRabbit rapporterade en lyckad status trots att dess kommentar angav att granskningen hoppades över för målgrenen. Ingen ny kodändring behövdes för de testade uppslagen.
