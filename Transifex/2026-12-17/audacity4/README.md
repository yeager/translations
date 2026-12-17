# Audacity 4 Swedish row review

Fresh Transifex API inventory for `o:audacity:p:audacity:r:audacity4` contains 4418 Swedish rows. 1720 have been reviewed and API-readback verified; 2698 remain. This includes 1,670 rows whose exact source and current target match the reviewed Audacity 3 PO, plus 50 individually reviewed rows from the new untranslated queue.

The Audacity 4.0.2 release is current. The inventory includes 199 empty targets. All 50 reviewed rows were submitted/read back (49 changes; one target already matched). Batch checks: terminal punctuation had zero mismatches; l10n-lint had zero errors and two documented warnings (a translator-credit length ratio and an internal colon omission in a long Nyquist error, where the natural Swedish sentence does not need the colon); svlang reported no writing-rule issue and one product-name hit (`Impact` in a sound-pack name).

`reviewed-rows-all.json` and `review-progress.json` track coverage. Batch artifacts include source, context, old target, reviewed target, API actions and readback. The Audacity Transifex TMX is kept at the root of `yeager/swedish-tm`.
