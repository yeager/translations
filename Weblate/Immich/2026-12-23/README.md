# Immich Swedish review — live delta 2026-12-23

Compared the current Weblate Swedish component and glossary with the full snapshot saved on 2026-12-22. Five live translation changes were inspected. Four acronym/compound changes were valid. One wording change had shifted the meaning of “This import path already exists.”; it was corrected to **Den här sökvägen finns redan.** and verified by API readback.

The main component remains 2,459/2,459 translated with no empty or fuzzy units. The glossary remains 12/12 translated. Weblate reports three failing checks, all tied to the intentional **EXIF** acronym spellings. `msgfmt --check` passes for both catalogs; `l10n-lint` reports 0 errors, with five contextual warnings reviewed. Full tool outputs and live unit snapshots are retained in the local work directory; the prior full review and audit are in the 2026-12-22 backup.

Weblate reports 0 approved strings. Translation changes are saved; approval remains a separate Weblate status.
