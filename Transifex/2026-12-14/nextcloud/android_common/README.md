# Nextcloud Android Common — Swedish review

Reviewed all 9 entries in `o:nextcloud:p:nextcloud:r:android-common` on 2026-12-14. Two strings were improved: “Konto saknas” → “Kontot saknas”, and the unnecessary space before the ellipsis in the redirecting message was removed. Plural minute/hour forms were checked and retained.

All 9 rows were read back from Transifex. `msgfmt --check` passes, l10n-lint reports 0 errors and 0 warnings, and svlang reports no anglicisms or writing-rule findings. The live API reports 0 reviewed flags because the connected membership has translator access.

Release eligibility checked against the official `nextcloud/android` releases: stable 35.1.0 was released on 2026-11-18, and the app store reports an update on the same date.
