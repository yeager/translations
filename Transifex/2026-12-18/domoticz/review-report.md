# Domoticz Swedish review — 2026-12-18

Reviewed rows 1216–1326 (111 strings) against the current Domoticz 2026.4 source and interface context. No source or target changes since the 2026-12-17 snapshot. Review tooling: l10n-lint (0 errors, 0 warnings), svlang writing rules (no findings), svlang svengelska (no anglicisms), Hunspell-SV (proper nouns/placeholders and compounds flagged for human disposition). Swedish Foss terminology consulted; no conflicting project term identified. Existing terminology entry for the icon picker category “Appliances” maps to “Apparater”; refined in this context to “Hushållsapparater” because the category contains kitchen/laundry appliances.

Proposed 15 target improvements are saved in `corrections-reviewed.json`. All 111 row decisions and current text are in `review-decisions.json`. No Transifex edits were accepted: API returned HTTP 403 `permission_denied` on the first write because the target translation is already marked reviewed; the account cannot alter reviewed strings. No rows were changed as a result. The proposed targets remain pending a reviewer with permission.

QA files: `l10n-lint.json`, `svlang-check.txt`, `svlang-style.txt`, `svlang-anglicisms.txt`, `hunspell-unknown.txt`. Source context: `domoticz-work/www/app/icons/dzIconPicker.js`, `domoticz-work/www/app/EnergyWeatherController.js`, `domoticz-work/www/views/energy_weather.html`, `domoticz-work/www/views/setup.html`, `domoticz-work/docs/dashboardDynamic.md`.

The current target rows already have Transifex `reviewed=true`; this does not establish that the remaining 111 received a line-by-line human review. They should not be counted as completed until an authorized reviewer can save the proposed corrections and reviewer action.
