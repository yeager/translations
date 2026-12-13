# Nextcloud Files: svensk granskning (2026-12-13)

Den aktuella resursen har 436 översatta strängar och inga tomma. Jämförelse mot granskad svensk TM gav 80 exakta träffar. De återstående 356 strängarna har radgranskats manuellt i nio block. Ett av raderna hade en tidigare sparad granskning från 12 december; den jämfördes med aktuell Transifex-text och behölls som befintlig granskningshistorik utan onödigt dubbelarbete.

83 översättningar korrigerades och verifierades genom API-avläsning efter skrivning. Ändringarna omfattar bland annat ägaröverföring, filnamnsanpassning för Windows, filval, sök- och statusmeddelanden, citattecken och grammatik.

Batchunderlagen innehåller API-snapshot före/efter, TM-matchning, radvisa beslut, PO-filer och verktygsresultat. `svlang` skrivregler, svengelska och konsekvenskontroll kördes för varje batch, liksom `l10n-lint`, `msgfmt --check` och Hunspell. Inga fel eller varningar från `l10n-lint` återstår efter korrigering.
