# Nextcloud Gestion — pågående radgranskning

180/1 039 rader radgranskade den 2026-12-13 i tre batcher; 10 korrigeringar skickades till Transifex och verifierades genom återläsning. Senaste färska avstämning av hela resursen visar oförändrat antal rader, 0 tomma mål och 0 skillnader i de 180 granskade källorna eller målen. Reviewerflaggor ändrades inte.

Batch 3 täckte fakturor i franskt läge och valutabenämningar. Fortsätt från rad 181; resursen är inte färdig.

`msgfmt --check` och `svlang skrivregler` passerade batchvis. `l10n-lint` gav 0 fel; notiser gäller EUR och de oförändrade chilenska valutabeteckningarna. Den enda varningen var den avsiktliga meningsdelningen av ett kommateckenfel i källan på rad 76. Hunspell flaggade namn och tekniska termer men inga nya ord lades till.
