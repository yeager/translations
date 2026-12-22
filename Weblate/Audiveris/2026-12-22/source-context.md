# Source context reviewed

Source tree: `Audiveris/audiveris`, branch `development`, commit `bf3eb149e5a83222e2d33f5bdde103e596b38da2` (2026-12-17). The downloaded English `GlobalMessages.properties` matches the source file byte-for-byte.

- `sig/inter/Inter.java` describes an `Inter` as a possible interpretation instance. In the selection action in `sig/ui/InterMenu.java`, `select.inters` selects all interpretations with the same shape. Swedish uses **symboltolkning** for this project concept.
- `sig/inter/AbstractChordInter.java` calculates duration from note shape and beam/flag count; this informed **notvärde**, **balkar**, and **flaggor**.
- In `AbstractChordInter.toString()`, `slot` is a time slot in a measure, followed by start offset and duration. Swedish uses **tidsposition**, **start**, and **notvärde**.
- `sig/ui/InterMenu.java` logs `relation.dumpOf(sig)` when the Dump menu item is selected. Swedish uses **Logga diagnostikdata**.
- `resources/GlobalMessages_fr.properties` and the Finnish, German, Romanian, and Chinese bundles were consulted as secondary context, never as automatic translations.
