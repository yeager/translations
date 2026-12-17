# Crowdin review: OpenProject meeting translations (dev)

Checked and completed 2026-12-17. Latest project release checked: OpenProject 18.0.2, published 2026-12-09 ([release page](https://github.com/opf/openproject/releases)).

## Component and status

- Project: OpenProject, project ID 36223.
- File/component: `en.yml`, file ID 7691, `dev` branch ID 7577; status active; no workflow ID.
- Swedish: 486/529 phrases (87%) and 2,526/2,882 words before review; after Crowdin reports 529/529 phrases and 2,882/2,882 words (100%). Approval progress stayed at 4%; the new and corrected candidates still need reviewer approval.
- Downloaded the full Swedish catalog once today and saved it as `sv-crowdin-full-before.yml`. Do not re-download it today.

## Reviewed work

- 170 translation forms reviewed and sent or matched to existing translations: 43 previously missing string IDs, 72 fuzzy-marked IDs, and 49 existing Swedish IDs corrected. Plural categories account for multiple forms per ID.
- Every submitted translation was read back from the Crowdin API; 0 readback mismatches. Existing exact translations were checked against the API rather than forced into duplicate submissions.
- The review covers meeting agendas, agenda items, recurring meetings, meeting outcomes, participant status, notifications and iCalendar/ICS settings. The terminology uses `dagordning`, `dagordningspunkt`, `restlista` and `mötestillfälle` in context.

## Validation

- YAML parse/build check and `msgfmt --check --check-format` passed on the full catalog and delta.
- `l10n-lint --language sv` (without `--gtk`): 0 errors on both; remaining warnings were assessed as valid Swedish plural reuse and punctuation differences.
- Hunspell `sv_SE`, svlang writing rules/naturalness, TBX terminology, TMX references, and explicit placeholder/plural/markup/line-break/accelerator comparisons were run. 0 TBX term misses and 0 format mismatches. TM matches were reference only; none auto-applied.
- Crowdin QA still lists 72 failed checks on the file after the update. The 15 records attached to changed strings are documented/reviewed in `postupload-report.json`; they are iCalendar/ICS spellcheck omissions, a comma punctuation false positive, Swedish `:e` ordinal syntax, and capitalization checks around format names. Hunspell and manual review confirm these are intentional technical spellings or valid Swedish.
- Spelling exceptions and lint notes are in `spelling-exceptions.md`.

## Crowdin API limitation

- The API allows adding translations and upvoting an existing translation, but approval attempts returned HTTP 403 (no proofreader permission). Existing fuzzy suggestions whose reviewed Swedish text was already exact could not be approved. The attempted upvotes were submitted; Crowdin's votes listing did not confirm the authenticated user's vote for 21 such rows, so these are explicitly marked unconfirmed in `upload-receipts.json`.
- Crowdin rejects duplicate translation submissions with HTTP 400. Two exact existing texts were found and read back for their exact string/category; the uploader recorded them without changing wording.

## Audit files

`component-before.json`, `component-list-before.json`, `component-list-preupload.json`, `en.yml`, `sv-crowdin-full-before.yml`, `sv-reviewed-full.yml`, `reviewed-full-all.po`, `reviewed-delta.po`, `reviewed-forms.json`, `reviewed-changes.json`, `format-checks*.json`, `l10n-lint-*.json`, `hunspell-*`, `svlang-*`, `meeting-terms.tbx`, `tbx-term-check.json`, `tm-audit.json`, `reviewed-api-qa.json`, `preupload-live-check.json`, `postupload-report.json`, and `upload-receipts.json`.
