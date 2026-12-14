# Nextcloud Android Library — Swedish review

Reviewed all 33 entries in `o:nextcloud:p:nextcloud:r:android-library` on 2026-12-14. Two diagnostic translations were improved: the connection-timeout message now reads naturally, and “Malformed URL” follows the termbank form “felaktig webbadress”. Existing client-certificate, synchronization, account, and placeholder terminology was checked against the reviewed Nextcloud TMX and Swedish FOSS terminology.

All 33 entries were read back from Transifex, including both plural forms. Placeholders match. `msgfmt --check` passes, l10n-lint reports 0 errors and 0 warnings, and svlang reports no anglicisms or writing-rule findings. Hunspell found no unknown words. Transifex review flags remain false because the connected membership has translator access.

Release eligibility checked against the official `nextcloud/android-library` releases: version 2.27.0 was released on 2026-11-18.
