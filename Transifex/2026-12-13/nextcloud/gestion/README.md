# Nextcloud Gestion — pågående radgranskning

120/1 039 rader radgranskade den 2026-12-13 i två batcher; 9 korrigeringar skickades till Transifex och verifierades genom återläsning. Senaste färska avstämning av hela resursen visar oförändrat antal rader, 0 tomma mål och 0 skillnader i de 120 granskade källorna eller målen. Reviewerflaggor ändrades inte.

Batch 1 täckte företagsbehörighet, mallar, avsändarprofiler, företagsbeskrivning och kontaktimport. Batch 2 täckte fakturor, produktordning, låsstatus, skatteregler och grundläggande navigering. Fortsätt från rad 121; resursen är inte färdig.

`msgfmt --check` och `svlang skrivregler` passerade batchvis. `l10n-lint` gav 0 fel; notiserna gäller valutakoden EUR och en avsiktlig meningsdelning i felmeddelandet på rad 76. Hunspell flaggade namn och tekniska termer men inga nya ord lades till.
