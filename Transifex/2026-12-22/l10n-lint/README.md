# l10n-lint Swedish review

Latest live Transifex API readback on 2026-12-22: 421 strings across three resources, all translated, all marked reviewed, and none empty.

The 408 strings already reviewed in earlier work were checked against the existing recent review backup. This pass inspected the 13 rows whose current API review flag had reset. Twelve unique strings had already been reviewed and read back; the remaining duplicate, “Unsupported file type. Use .po or .ts files.” in the `l10n-lint-pot` resource, was checked against the already reviewed GTK resource entry, verified against Swedish TM and terminology data, and marked reviewed. Its API readback now confirms both the Swedish text and reviewed status.

For the duplicate row, `l10n-lint`, `svlang check`, `svlang skrivregler --enable-interpunktion`, and `svlang svengelska` report no findings. Hunspell reports `.po-` and `.ts-filer.` because it splits file extensions as words; those are literal filename forms and were checked against the source. Full live API data and tool outputs are saved alongside this report.
