# GitLab Swedish Crowdin review: `gitlab.pot`

**Date:** 2026-12-17

**Project/file:** GitLab (project 288872), `gitlab.pot` (file 16, `/master/locale/gitlab.pot`)

**Release checked:** GitLab 19.6.4 (2026-12-15); 19.7 was listed as upcoming, not stable.

## Result

The file is now 37,782/37,782 translated (100%), up from 37,741/37,782 (99%). I added 41 previously untranslated strings and corrected zero existing translations. Two strings have two plural forms each, so Crowdin received 43 translation forms. The post-upload query finds no untranslated strings.

## Source and workflow checks

Before editing and again before upload, Crowdin reported an active gettext file and no configured workflow (`workflowId: null`). All 41 source revisions were unchanged and all 41 strings were still untranslated immediately before submission. The project already had 428 QA failures across its existing 37,741 translations; Crowdin's validation endpoint reported zero issues for these 43 new forms before upload.

The full source-download endpoint and translation-build endpoint both returned HTTP 403. The editor started a complete offline export and completed its progress dialog, but no file appeared in `Hämtningar`. The browser policy rejected access to its internal downloads page. Therefore this archive contains the complete 41-row missing-source snapshot and each server receipt, but not a full source/target catalog. This limitation is recorded rather than presenting the partial snapshot as a full-file download.

## Review and validation

- Reviewed every missing string against its source text, Crowdin context/namespace, existing GitLab Swedish usage, and technical meaning.
- Checked all `%{…}` placeholders, plural categories, code identifiers, URL-like values, markup, line breaks, ampersands, `!%{iid}`, `#%{id}`, `:warning:`, and the numeric example `123`.
- `msgfmt --check --check-format` passed on the reviewed PO and its source reference.
- `l10n-lint --language sv` reported zero errors and one warning for the space before GitLab's `!%{iid}` merge-request identifier. The source uses this space and `!` is the required technical identifier prefix; it is retained and documented.
- Hunspell with `sv_SE` reported no unknown Swedish words after excluding code placeholders and the icon token from spellcheck input. Reasonable technical, brand, and compound-word exceptions are listed in `spelling-exceptions.md` and `spelling-exceptions.pws`.
- `svlang` rated naturalness 10/10; the Swedish writing-rules check found no errors. Technical names and placeholders explain its frequency-list flags.
- The 12-term TBX check found no misses across applicable strings.
- TM review covered 1,918 Crowdin units. Two exact candidates applied only to the singular form of “Public key”; the plural forms were reviewed independently and not accepted automatically.
- All 43 submitted forms were fetched again by translation ID; every response matched the reviewed text exactly.

## Files

`reviewed-delta.po` contains the 41 reviewed entries. `upload-payload.json` preserves the GitLab context namespace expected by Crowdin. `component-preflight-and-missing.json` stores the complete set of missing source entries and baseline component metadata. `upload-receipts.json`, `postupload-report.json`, and the validation artifacts record the upload and checks.

## Blocker

The API and editor did not provide an accessible full source/target export in this session. The 41-row missing-string work itself is complete and verified on Crowdin; full-file archival could not be completed.
