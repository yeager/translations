# CjLib Swedish review — 2026-12-10

Manually audited all 137 current Swedish rows in the two Transifex resources (`administration-language` and `administration-system-language`). All 137 are translated. The fresh API snapshot had 106 rows already marked reviewed and 31 not reviewed.

The API accepted and returned two verified corrections: “Cron Secret Key” → “Hemlig nyckel för cron” and the deactivation error now explicitly mentions the license key. The 30 remaining corrections are documented in `review-137.json` and the corrected PO/TMX, but the account cannot edit entries already marked reviewed. Transifex returned `permission_denied` for those rows; see `api-permission-blocker.json`. The most severe locked defect is a truncated Cron URL help translation which omits the email notification behavior and the 60-per-10-minute limit.

`reviewed-137.sv.po` and `sv-transifex-cjlib.tmx` hold the fully reviewed targets, including the 30 pending reviewer corrections. `live.json` is the latest Transifex API readback. `changes-audit.json` contains exact readbacks for writes.

QA: `msgfmt --check` passes (137 translated messages); l10n-lint reports 0 errors and only triaged punctuation/informational findings; svlang mean naturalness is recorded in `qa-summary.json`, with no Swedish writing-rule findings. Hunspell flags a small set of proper names, technical tokens and abbreviations. The missing valid verb lemma `avpublicera` was added to `yeager/hunspell-sv` on `main` and its six forms were verified; no package release was created. See `tool-change.json`.
