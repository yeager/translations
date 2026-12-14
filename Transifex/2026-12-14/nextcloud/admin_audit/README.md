# Nextcloud Admin Audit — Swedish review

Reviewed all 2 entries in `o:nextcloud:p:nextcloud:r:admin_audit` on 2026-12-14. The app title was changed from “Granskning och loggning” to “Granskningsloggning”, matching the feature’s audit-log purpose and Swedish terminology elsewhere in the checked corpus. The description already accurately explains logging file access and sensitive actions.

The Transifex API accepted the title change, and both rows were read back. `msgfmt --check` passes, l10n-lint reports 0 errors and 0 warnings, and svlang reports no anglicisms or writing-rule findings. Transifex review flags remain false because the connected membership has translator access.

Eligibility checked against the official Nextcloud release schedule: version 35 was released 2026-09-16 and received maintenance release 35.0.4 on 2026-12-10.
