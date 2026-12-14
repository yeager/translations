# Nextcloud Android Deck — Swedish review

Reviewed all 343 rows in `o:nextcloud:p:nextcloud:r:android-deck` on 2026-12-14. Ninety-five translations were improved and submitted through the Transifex API. Each row was fetched again; all 343 matched the live target. All placeholders and Android escaped-newline sequences were checked.

Four additional suggestions affect rows that Transifex already marks reviewed. They are preserved in `report.json` and were not submitted because the API rejects changes to reviewed entries. The API reports 31 reviewed rows in total; the connected membership otherwise has translator access.

Terminology was compared with the existing Nextcloud TMX, including `Clone board` → `Duplicera tavla`, `Due date` → `Förfallodatum`, and `Tags` → `Taggar`. The termbank’s `Snapshot` → `Ögonblicksbild` was also followed.

The project qualifies under the 24-month release limit: the official repository’s `1.26.3` tag is dated 2026-08-12.

Validation: `msgfmt --check` passes; l10n-lint reports 0 errors. Its 3 warnings are expected identical Swedish singular/plural forms (`kort` and `uppladdningsfel`). svlang reports no anglicisms or writing-rule findings. Hunspell findings are technical names, product names, and strings containing code/markup.
