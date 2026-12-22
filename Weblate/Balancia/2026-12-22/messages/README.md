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
