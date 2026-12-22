# Balancia `messages` — Swedish continuation (2026-12-22)

## Current project and workflow

- Latest release: [v3.1.0](https://github.com/sebitr/balancia/releases/tag/v3.1.0), published 2026-12-15. The project is a PWA/web app, not an Android app.
- Before the work, Weblate reported 1,828/3,656 translated, 0 fuzzy and 23 failing checks. The file export and source template were downloaded once today; the API reported 1,828 empty units. No already translated strings were edited.
- Initial API preflight showed the component unlocked. On submission of the locally reviewed batch, Weblate returned HTTP 403, `This translation is currently locked`, accepted 0. A fresh API check then showed `locked: true`, `auto_lock_error: true`.
- Weblate’s latest repository change records a failed rebase of 25 queued commits into `messages/sv.json` with an `add/add` conflict and an interactive rebase left in progress (2026-12-21). Repository access is permission denied for this account, so the conflict cannot be repaired through the available API credential.
- After the failed attempt: 1,828/3,656 translated, 0 fuzzy, 23 failing checks. No target changed.

## Prepared work

- Batch 0024 contains 100 translations prepared locally on 2026-12-02. It was rechecked against the current Weblate English source and current empty-unit list: all 100 paths and source strings still match, and all 100 remain empty.
- JSON parsing and `l10n-lint --language sv` without `--gtk` passed with 0 errors/0 warnings. `svlang` writing rules and anglicism checks are clean. Swedish Hunspell flags only preserved ICU selectors/variables, markup domain `domain`, and product name `Shortcut`; no ordinary Swedish spelling error remains.
- Custom structural checks pass for ICU variable names, plural selectors and `#` placeholders, markup, accelerator counts and line breaks. The project glossary has no Swedish terms to check; no direct Balancia TBX termbase is available. The project-specific TM exact-candidate cache returned no matches and none was accepted.
- Current source file from Weblate contains 3,656 leaves. The once-downloaded Swedish export contains 3,653 keys and omits three currently empty keys (`serverErrors.passwordAlreadySet`, `userSettings.passwordSaveFirst`, `userSettings.passwordWasSet`). A local working file was reconstructed with those three empty values, without modifying existing translations.
- GitHub `main/messages/en.json` currently has 4,064 leaves and is ahead of Weblate’s source template. The 100-unit batch was checked against Weblate’s own source file, which is authoritative for this upload.

## Next step

A maintainer must resolve Weblate’s repository rebase conflict and clear the component lock. The prepared batch can then be uploaded and verified by API. No further upload retries were made after the lock was confirmed.

## Batch 0025 local review

- Prepared the next 100 empty units (positions 1931–2030) from Weblate’s current source. The UI text explains connecting Claude, ChatGPT and editor clients to the Balancia MCP server, consent and permissions, and importing backups. The component is a PWA/web app.
- Refetched all 100 individual units before staging: every context and source still matched, every target remained empty and non-fuzzy. Component API still reports `locked: true`, `auto_lock_error: true`; no write was attempted.
- This brings the local working copy to 2,028/3,656 non-empty strings (1,628 still empty). Server statistics remain 1,828/3,656; no target changed.
- JSON parse and key/placeholder/markup/newline checks passed. `l10n-lint` without `--gtk`: 100 entries, 0 errors and 0 warnings for the delta; the full local catalog reports only the 1,628 expected empty strings. `svlang` writing rules and anglicism checks are clean. Comprehensive `svlang` naturalness is 9.5/10; its three long-sentence notices cross adjacent short UI labels in the plain-text input and do not identify a translation defect. Swedish Hunspell flags only documented product names, exact external UI labels and technical identifiers in `hunspell-exceptions-0025.md`.
- Exact source lookup in the Weblate, Crowdin and GNOME TM exports found 8 candidates. Common labels were checked in context; `No file chosen` was translated as `Ingen fil har valts` rather than adopting the context-free `Ingen fil vald` suggestion. The remaining candidates were considered individually and none was accepted solely from TM.
- The Weblate glossary has no Swedish terms and there is no project TBX termbase to validate. No conflicts were found with the project’s existing Swedish wording for `AI-assistenter`, read-only access or MCP.
- The latest upload attempt was not repeated. The 100 reviewed targets remain local until a maintainer repairs the Weblate rebase conflict and clears the lock.

## Batch 0026 local review

- Rechecked 100 more current empty units, positions 2031–2130, against the saved Weblate source and individual unit API responses. All contexts and source strings still match, all targets are empty, and none is fuzzy.
- Reviewed each string using the current React import and member-management source context. Clarified when import data is saved, improved the member balance wording, and kept the visible fingerprint description aligned with the implementation, which stores a normalized hash. The example name is localized as `Kalle`.
- Delta JSON and terminology lint pass with 0 errors and 0 warnings. The full working catalog has 3,656 leaves and 2,128 non-empty values; 1,528 are still empty. Full structural lint with `missing-translation` excluded reports 0 errors and 0 warnings; the normal full lint reports only the 1,528 expected empty translations.
- Custom checks pass for placeholders, ICU variables and selectors, plural `#`, markup, line breaks and boundary whitespace. `svlang` reports no writing-rule errors or anglicisms. Per-string naturalness averages 9.93/10; the two short status labels `Inget konto · länken har ännu inte använts` and `Skapades {date}` trigger passive-voice heuristics, but are grammatical and fit their compact status/date contexts. Hunspell flags only the product names `Balancia` and `Splitwise`.
- Exact lookup in the local Weblate, GNOME and Crowdin Swedish TMX files returned 46 candidates for 16 source strings. Candidates were checked individually; no uncertain suggestion was accepted. Weblate has no Swedish glossary terms for this component and no Balancia TBX termbase is available.
- Latest Weblate API recheck: `messages` remains locked (`locked: true`, `auto_lock_error: true`); stats remain 1,828/3,656 translated, 0 fuzzy, 23 failing. Repository workflow API is still forbidden (403). No upload was attempted. The component remains blocked until its maintainer resolves the queued rebase conflict.
- Latest project release remains v3.1.0, published 2026-12-15.


## Batch 0027 local review (2026-12-22)

- Prepared and reviewed the next 100 empty units (current `state:empty` page 4), covering group members and member balance/statistics views. Upstream is active: v3.1.0 was released 2026-12-15; current source commit `f8d01713` is dated 2026-12-21.
- The 100 current Weblate contexts and English sources matched the once-downloaded Weblate source export. All 100 targets remain empty and non-fuzzy, and were empty in the local working catalog. The completed local catalog now has 2,228/3,656 non-empty values (1,428 still empty). Also corrected one existing translation at `inviteLink.unclaimed`: the singular ICU branch had an invalid `#` marker despite the English source using literal `1 person`. This correction is local only while the component is locked.
- Batch JSON parsing, delta and full-catalog `l10n-lint` without `--gtk` (Weblate English reference, missing-translation rule excluded): 0 errors/0 warnings. Custom ICU variable/selector/number-format, `#`, markup, URL, newline, whitespace and accelerator checks pass. `svlang` writing-rule and anglicism checks on the delta pass. Hunspell flags only preserved ICU identifiers, selectors, tag names and number skeleton fragments; exact flags are documented. Ten exact TM candidates were reviewed individually; none was auto-accepted. The glossary has 0/0 terms.
- `svlang check` flags the nested ICU `shareFootnote` length and writes punctuation around the preserved ICU number skeleton; both are documented format false positives.
- A fresh API check confirms `messages` remains locked (`locked: true`, `auto_lock_error: true`). The 100 contexts still match the live empty queue; stats are unchanged at 1,828/3,656, 0 fuzzy and 23 failing checks. No upload was attempted.
- Changes: 100 new translations and 1 correction to an existing translation, prepared locally; none reached the server. Files: [`delta-0027.json`](delta-0027.json), [`reviewed-delta-0027.json`](reviewed-delta-0027.json), [`correction-existing-0027.json`](correction-existing-0027.json), [`reviewed-all-delta-0027.json`](reviewed-all-delta-0027.json), [`sv-working-after-0027.json`](sv-working-after-0027.json), [`review-0027.diff`](review-0027.diff), [`qa-summary-0027.json`](qa-summary-0027.json), and [`review-notes-0027.md`](review-notes-0027.md).


## Batch 0028 local review (2026-12-22)

- Rechecked the Weblate component list, English source, Swedish stats and workflow before this batch. The project is active: v3.1.0 was released 2026-12-15 and `main` has a 2026-12-21 commit.
- Prepared and reviewed 100 additional current empty units, positions 2231–2330, covering group/member statistics and recurring expenses. Live checks of all 100 translated-unit IDs confirmed the source and context still match; all targets remain empty and non-fuzzy. Current UI code at upstream commit `f8d01713` was consulted for the statistics and recurring-expense wording.
- Local progress increased from 2,228/3,656 to 2,328/3,656 non-empty values (1,328 remaining). Weblate remains at 1,828/3,656, 0 fuzzy and 23 failing checks; no translations were uploaded because `locked: true` and `auto_lock_error: true`. Workflow API returns 404; repository API returns 403.
- JSON, delta and full-catalog `l10n-lint` without `--gtk` (terminology enabled), and full/delta placeholder, ICU selector/plural, markup, URL, percent, newline, `#` and whitespace checks all pass. `svlang` writing rules and anglicism checks are clean. Per-string naturalness averages 10.0/10. Hunspell flags only documented ICU/markup identifiers. The full FOSS TBX parsed as XML (325,971 entries); the project glossary has no terms. Weblate/GNOME/Crowdin TM candidates were reviewed individually; context-free or corrupted matches were rejected.
- No upload or server readback was attempted after the lock was confirmed. Gitleaks found no leaks in the review archive. The reviewed delta and local full working file are archived here pending a maintainer repair/unlock. See [`review-report-0028.md`](review-report-0028.md).

## Batch 0029 local review (2026-12-22)

- Checked the current Weblate project components, Swedish statistics and workflow before starting. `messages` remains locked (`locked: true`, `auto_lock_error: true`); workflow API returns 404. Swedish stats remain 1,828/3,656 translated, 0 fuzzy, 23 failing checks.
- Confirmed the project is active: v3.1.0 released 2026-12-15 and upstream `main` commit `f8d01713` dated 2026-12-21.
- Rechecked the next 100 live empty, non-fuzzy units (positions 2331–2430); all source/context values match. Reviewed the group settings and transaction detail source at the current upstream commit.
- Added 100 strings locally, no existing-string corrections. Local total is 2,428/3,656 translated; 1,228 remain empty. Server unchanged because the lock blocks uploads.
- Delta and full `l10n-lint` without `--gtk`, JSON parsing, full/delta structural checks, `svlang` writing rules, anglicism and naturalness checks all pass. Per-string naturalness is 10.0/10 with no low-scoring strings. Hunspell flags only runtime/ICU identifiers, documented in `hunspell-exceptions-0029.md`. TBX is valid and glossary has no terms. TM candidates were reviewed individually.
- See [`review-report-0029.md`](review-report-0029.md), [`reviewed-delta-0029.json`](reviewed-delta-0029.json), [`delta-0029-nested.json`](delta-0029-nested.json), [`sv-working-after-0029.json`](sv-working-after-0029.json), and [`diff-0029.patch`](diff-0029.patch). No upload/readback was attempted after the lock was confirmed.

## Batch 0030 local review (2026-12-22)

- Current API preflight: Swedish `messages` 1,828/3,656 (50%), 0 fuzzy, 23 failing checks; component locked with `auto_lock_error=true`. Workflow endpoint returns 404. No upload attempted.
- Latest release v3.1.0 was published 2026-12-15; current upstream main commit f8d01713 is dated 2026-12-21.
- Rechecked 100 live empty/non-fuzzy targets (positions 2431–2530), covering account emails and server errors. Source/context matches for all 100 before and after review; all remained empty/non-fuzzy on the server. Added 100 locally, corrected 0 existing strings. Local progress: 2,528/3,656, with 1,128 empty.
- Current email/error source code was reviewed at upstream commit f8d01713. JSON, delta/full l10n-lint without `--gtk`, structural checks, `svlang` writing/consistency/naturalness, anglicism and Hunspell checks pass with documented exceptions. TBX and exact TM candidates were reviewed individually.
- Full report: [`review-report-0030.md`](review-report-0030.md); final live check [`postflight-0030.json`](postflight-0030.json); delta [`reviewed-delta-0030.json`](reviewed-delta-0030.json); full local working file [`sv-working-after-0030.json`](sv-working-after-0030.json); exact diff [`diff-0030.patch`](diff-0030.patch).

## Batch 0031 local review (2026-12-22)

- Current API preflight: `messages` 1,828/3,656 (50%), 0 fuzzy, 23 failing checks; lock remains active (`auto_lock_error=true`). Workflow API returns 404. Latest release v3.1.0 was published 2026-12-15.
- Rechecked 100 live empty/non-fuzzy targets (positions 2531–2630) before and after review; all source/context values match. Added 100 locally, corrected 0 existing strings. Local progress: 2,628/3,656, with 1,028 empty. Server unchanged.
- Reviewed current upstream passkey, notification, recurring and profile source. Delta/full l10n-lint without `--gtk`, JSON and structural checks, `svlang` writing/consistency/naturalness/anglicism, Hunspell, TM and TBX checks are recorded; no QA errors. No upload while locked.
- Details: [`review-report-0031.md`](review-report-0031.md); delta [`reviewed-delta-0031.json`](reviewed-delta-0031.json); local full file [`sv-working-after-0031.json`](sv-working-after-0031.json); diff [`diff-0031.patch`](diff-0031.patch).


## Balancia batch 0032 local review (2026-12-22)

- Checked current components, Swedish statistics and workflow, plus latest release/source activity. Latest release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate `messages` remains locked (`auto_lock_error=true`); workflow API returns 404 and repository API 403.
- Reviewed 100 live empty/non-fuzzy strings (positions 2631–2730) with current source context, for notification settings/actions and receipt scanning. Live postflight confirms all source/context pairs still match and targets remain empty/non-fuzzy. Added 100 locally, corrected 0; local progress 2,728/3,656, 928 empty. Server remains 1,828/3,656, 0 fuzzy, 23 failing checks. No upload attempted.
- JSON and structural validation pass. Delta/full `l10n-lint` without `--gtk`: 0 errors/0 warnings. Custom placeholder, markup, URL, percent, newline, whitespace and ICU checks pass. `svlang` writing, anglicism and consistency checks pass; naturalness average 9.97/10. Hunspell and TM/TBX review notes are documented.
- See [`review-report-0032.md`](review-report-0032.md), [`reviewed-delta-0032.json`](reviewed-delta-0032.json), [`sv-working-after-0032.json`](sv-working-after-0032.json), [`diff-0032.patch`](diff-0032.patch), and [`postflight-0032.json`](postflight-0032.json).


## Balancia batch 0033 local review (2026-12-22)

- Fresh Weblate preflight: `messages` remains locked (`auto_lock_error=true`), workflow API 404, repository API 403. Stats: 1,828/3,656 (50%), 0 fuzzy, 23 failing checks. Latest release v3.1.0 (2026-12-15); upstream main commit `f8d01713` dated 2026-12-21.
- Reviewed 100 current empty strings (positions 2732–2831) against receipt review, item assignment and reminder source code. Added 100, corrected 0. Local total is 2,828/3,656 (828 empty); server unchanged. Live postflight verified all IDs, source/context pairs and empty/non-fuzzy targets. No upload while locked.
- `msgfmt --check`, delta/full `l10n-lint` without `--gtk`, custom structure checks, `svlang`, Hunspell, TBX and TM reviews are recorded. Delta/full lint have 0 errors/warnings; naturalness is 10/10 with no low scores.
- Details: [`review-report-0033.md`](review-report-0033.md), [`reviewed-delta-0033.json`](reviewed-delta-0033.json), [`sv-working-after-0033.json`](sv-working-after-0033.json), [`diff-0033.patch`](diff-0033.patch), and [`postflight-0033.json`](postflight-0033.json).


## Balancia batch 0034 local review (2026-12-22)

- Fresh Weblate preflight: `messages` remains locked (`auto_lock_error=true`), workflow API 404, repository API 403. Stats: 1,828/3,656 (50%), 0 fuzzy, 23 failing checks. Latest release v3.1.0 (2026-12-15); upstream main commit `f8d01713` dated 2026-12-21.
- Reviewed 100 current empty strings (positions 2832–2931) against reminder and add-entry source code. Added 100, corrected 0. Local total is 2,928/3,656 (728 empty); server unchanged. Live postflight verified IDs and source/context pairs, and confirms targets remain empty/non-fuzzy. No upload while locked.
- `msgfmt --check`, delta/full `l10n-lint` without `--gtk`, custom structure checks, `svlang`, Hunspell, TBX and TM reviews are recorded. Delta/full lint have 0 errors/warnings; naturalness is 10/10 with no low scores. Swedish decimal example `0,00` is used.
- Details: [`review-report-0034.md`](review-report-0034.md), [`reviewed-delta-0034.json`](reviewed-delta-0034.json), [`sv-working-after-0034.json`](sv-working-after-0034.json), [`diff-0034.patch`](diff-0034.patch), and [`postflight-0034.json`](postflight-0034.json).


## Balancia batch 0035 local review (2026-12-22)

- Fresh Weblate preflight: `messages` remains locked (`auto_lock_error=true`), workflow API 404, repository API 403. Stats: 1,828/3,656 (50%), 0 fuzzy, 23 failing checks. Latest release v3.1.0 (2026-12-15); upstream main commit `f8d01713` dated 2026-12-21.
- Reviewed 100 current empty strings (positions 2932–3031) against split, category and recurrence source code. Added 100, corrected 0. Local total is 3,028/3,656 (628 empty); server unchanged. Live postflight verified IDs and source/context pairs, and confirms targets remain empty/non-fuzzy. No upload while locked.
- `msgfmt --check`, delta/full `l10n-lint` without `--gtk`, custom structure checks, `svlang`, Hunspell, TBX and TM reviews are recorded. Delta/full lint have 0 errors/warnings; naturalness is 9.95/10. ICU branch formatting is preserved.
- Details: [`review-report-0035.md`](review-report-0035.md), [`reviewed-delta-0035.json`](reviewed-delta-0035.json), [`sv-working-after-0035.json`](sv-working-after-0035.json), [`diff-0035.patch`](diff-0035.patch), and [`postflight-0035.json`](postflight-0035.json).


## Balancia batch 0036 local review (2026-12-22)

- Fresh Weblate preflight: `messages` remains locked (`auto_lock_error=true`), workflow API 404, repository API 403. Stats: 1,828/3,656 (50%), 0 fuzzy, 23 failing checks. Latest release v3.1.0 (2026-12-15); upstream main commit `f8d01713` dated 2026-12-21.
- Reviewed 100 current empty strings (positions 3032–3131) against receipt, repayment, entry and voice-control source code. Added 100, corrected 0. Local total is 3,128/3,656 (528 empty); server unchanged. Live postflight verified IDs and source/context pairs, and confirms targets remain empty/non-fuzzy. No upload while locked.
- `msgfmt --check`, delta/full `l10n-lint` without `--gtk`, custom structure checks, `svlang`, Hunspell, TBX and TM reviews are recorded. Delta/full lint have 0 errors/warnings; naturalness is 10/10.
- Details: [`review-report-0036.md`](review-report-0036.md), [`reviewed-delta-0036.json`](reviewed-delta-0036.json), [`sv-working-after-0036.json`](sv-working-after-0036.json), [`diff-0036.patch`](diff-0036.patch), and [`postflight-0036.json`](postflight-0036.json).


## Balancia batch 0037 local review (2026-12-22)

- Reviewed 100 current empty strings (positions 3132–3231); added 100 and corrected 0. Local progress: 3,228/3,656 (428 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 100 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk`, structural checks, `svlang`, Hunspell, TBX and TM review completed. Delta and full lint have 0 errors/warnings; naturalness is 10/10.
- Details: [`review-report-0037.md`](review-report-0037.md), [`reviewed-delta-0037.json`](reviewed-delta-0037.json), [`sv-working-after-0037.json`](sv-working-after-0037.json), [`diff-0037.patch`](diff-0037.patch), [`postflight-0037.json`](postflight-0037.json).


## Balancia batch 0038 local review (2026-12-22)

- Reviewed 100 current empty strings (positions 3232–3331); added 100 and corrected 0. Local progress: 3,328/3,656 (328 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 100 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk`, structural checks, `svlang`, Hunspell, TBX and TM review completed. Delta and full lint have 0 errors/warnings; naturalness is 10/10.
- Details: [`review-report-0038.md`](review-report-0038.md), [`reviewed-delta-0038.json`](reviewed-delta-0038.json), [`sv-working-after-0038.json`](sv-working-after-0038.json), [`diff-0038.patch`](diff-0038.patch), [`postflight-0038.json`](postflight-0038.json).


## Balancia batch 0039 local review (2026-12-22)

- Reviewed 100 current empty strings (positions 3332–3431); added 100 and corrected 0. Local progress: 3,428/3,656 (228 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 100 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk`, structural checks, `svlang`, Hunspell, TBX and TM review completed. Delta and full lint have 0 errors/warnings; naturalness is 9.98/10.
- Details: [`review-report-0039.md`](review-report-0039.md), [`reviewed-delta-0039.json`](reviewed-delta-0039.json), [`sv-working-after-0039.json`](sv-working-after-0039.json), [`diff-0039.patch`](diff-0039.patch), [`postflight-0039.json`](postflight-0039.json).


## Balancia batch 0040 local review (2026-12-22)

- Reviewed 100 current empty strings (positions 3432–3531); added 100 and corrected 0. Local progress: 3,528/3,656 (128 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 100 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk` and with terminology, structural checks, `svlang`, Hunspell, TBX and TM review completed. All lint runs have 0 errors/warnings; naturalness is 9.98/10.
- Details: [`review-report-0040.md`](review-report-0040.md), [`reviewed-delta-0040.json`](reviewed-delta-0040.json), [`sv-working-after-0040.json`](sv-working-after-0040.json), [`diff-0040.patch`](diff-0040.patch), [`postflight-0040.json`](postflight-0040.json).


## Balancia batch 0041 local review (2026-12-22)

- Reviewed 100 current empty strings (positions 3532–3631); added 100 and corrected 0. Local progress: 3,628/3,656 (28 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 100 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk` and with terminology, structural checks, `svlang`, Hunspell, TBX and TM review completed. All lint runs have 0 errors/warnings; naturalness is 9.97/10.
- Details: [`review-report-0041.md`](review-report-0041.md), [`reviewed-delta-0041.json`](reviewed-delta-0041.json), [`sv-working-after-0041.json`](sv-working-after-0041.json), [`diff-0041.patch`](diff-0041.patch), [`postflight-0041.json`](postflight-0041.json).


## Balancia batch 0042 local review (2026-12-22)

- Reviewed the final 28 current empty strings; added 28 and corrected 0. Local progress: 3,656/3,656 (0 empty); server remains 1,828/3,656, 0 fuzzy.
- Release v3.1.0 (2026-12-15); upstream main commit `f8d01713` (2026-12-21). Weblate remains locked (`auto_lock_error=true`); workflow 404/repository 403. Postflight verified all 28 source/context pairs; server targets remain empty. No upload attempted.
- `msgfmt`, delta/full `l10n-lint` without `--gtk` and with terminology, structural checks, `svlang`, Hunspell, TBX and TM review completed. All lint runs have 0 errors/warnings; naturalness is 9.95/10.
- Details: [`review-report-0042.md`](review-report-0042.md), [`reviewed-delta-0042.json`](reviewed-delta-0042.json), [`sv-working-after-0042.json`](sv-working-after-0042.json), [`diff-0042.patch`](diff-0042.patch), [`postflight-0042.json`](postflight-0042.json).


## Balancia upload attempt — 2026-12-22

Submitted the complete reviewed `sv-working-after-0042.json` by API (`method=translate`, `conflicts=ignore`). Weblate returned HTTP 403, “This translation is currently locked”; no content was accepted. Fresh postflight: component locked with `auto_lock_error=true`; Swedish stays 1,828/3,656 (50%), 0 fuzzy, 23 failing checks. Awaiting maintainer resolution of the repository rebase conflict. See `upload-attempt-2026-12-22.md`.
