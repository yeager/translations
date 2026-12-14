# Nextcloud Auto Currency — Swedish review

Reviewed all 59 source/target rows in the live Transifex resource `o:nextcloud:p:nextcloud:r:autocurrency` on 2026-12-14. Ten translations were improved and submitted through the Transifex API; every row was fetched again and matched the expected target.

Validation: `msgfmt --check` passes; l10n-lint reports 0 errors and 0 warnings; svlang reports no anglicisms or writing-rule findings; placeholders and newline counts match across every source/target pair.

Transifex still reports 0 strings as reviewed. The connected membership has translator access, so the review flags could not be set. `autocurrency-reviewed.json` distinguishes the line-by-line local review and successful readback from Transifex's `reviewed` flag.
