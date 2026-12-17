# Stavnings- och verktygsundantag, batch 004

- `arbetspaketidentifierare`: korrekt svensk sammansättning för work package identifier; Hunspell och Crowdin QA känner inte igen det tekniska fackordet.
- `tim`: vedertagen kortform av timme i kompakta tidsangivelser; Hunspell och Crowdin QA flaggar den.
- 16 `same-plurals`-varningar från l10n-lint är giltiga svenska former där singular/plural inte skiljer sig, bl.a. `projekt`, `år`, `arbetspaket`, `jobb`, `delobjekt`, `problem`, `min` och uttrycket `och %{count} till`. Svensk böjning är granskad manuellt.
- Svlang varnar om långa meningar eftersom PO-poster sammanfogas till en enda text vid den här körningen; varningarna sammanfaller med intilliggande korta UI-etiketter, inte enskilda översättningar. Granskning av strängarna var för sig visar naturlig svenska.

Inga verkliga stavfel lämnades kvar.
