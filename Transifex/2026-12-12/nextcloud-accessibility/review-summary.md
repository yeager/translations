# Nextcloud Accessibility Swedish review — 2026-12-12

Compared all 14 current Accessibility strings against the existing manually reviewed TMX. Every current source and target now matches the saved reviewed entry. One live target had drifted and was restored to the reviewed TM translation via the Transifex API; the new target was read back successfully.

The account can edit this translation, but Transifex rejected setting its reviewed flag (`403: You do not have the permission to review the resource translation`). The TMX records the manual review and today’s live synchronization separately so the status is accurate.
