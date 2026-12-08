# LMMS — Transifex review checkpoint (2026-12-08)

## Scope and status

- Main application resource (`lmms`): 3,048 Swedish translations; 19 were marked reviewed on initial inventory, 3,029 unreviewed.
- Active website resource (`lmms.io`): 205 translations, all unreviewed.
- Archived website resource (`lmms.io.pot`): 165 translations marked reviewed; 3 have empty targets.
- Cataclysm is paused at the user's request and excluded from active work.

## Completed in this pass

Reviewed terminology instances where the English source contains “plugin”/“plug-in”. Replaced Swedish “tillägg”/“plugin” with “insticksmodul” and its inflections in 46 editable main-resource rows. Transifex API readback confirmed all 46 exact values. One matching row was already marked reviewed and the API returned permission denied when attempting to alter it; preserved for follow-up if reviewer permissions permit.

The other LMMS rows have not yet received a full line-by-line linguistic review. The live snapshots and exact row receipts are stored beside this checkpoint.

## Review tools and terminology

- Applied the `swedish-foss-terminology` term rule: “insticksmodul” replaces the Swedish borrowing “plugin”; product identifiers remain untouched.
- Added `insticksmodul` with noun inflection to both local `hunspell-sv` dictionaries and added its forms to `test-words.txt`, because the dictionary previously rejected the accepted term. Hunspell now accepts `insticksmodul`, `insticksmodulen`, `insticksmoduler` and `insticksmodulerna`.
- Ran `sv-lang` on the edited translation set. It reports a naturalness score of 10/10; the automated writing-rule output includes spacing warnings from HTML/code-formatted strings and needs contextual review during the full row pass.
- No LMMS-specific TMX exists in the checked local TM snapshot; no unrelated TM was changed.

## Active website resource corrections

Five clear language improvements were applied to `lmms.io` and read back exactly from Transifex: making the AppImage executable, clarifying the 32-/64-bit Windows download choice, using “skriva på e-postlistan”, and standardizing “betaversioner”. I have now reviewed the first 100 shorter website strings line by line and applied 24 clear corrections across the examined rows. The remaining 105 website rows (83 shorter strings and 22 longer strings) still need review.
