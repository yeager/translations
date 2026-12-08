# LMMS — Transifex review checkpoint (2026-12-08)

## Scope and status

- Main application (`lmms`): 3,048 Swedish rows. At initial inventory 19 were marked reviewed on Transifex and 3,029 were unreviewed. A terminology pass corrected 46 editable rows; 1 additional row was locked because it is already reviewed. Full linguistic review of the main resource remains outstanding.
- Active website (`lmms.io`): 205 rows. All 183 shorter rows have now been reviewed line by line; 22 longer rows remain.
- Archived website resource (`lmms.io.pot`): 165 rows were marked reviewed, but 3 translations are empty and remain to be checked.
- Cataclysm is paused at the user's request.

## Changes saved to Transifex

- Updated 46 main-resource strings that translated English “plugin”/“plug-in” as “tillägg” or “plugin”, using the accepted term “insticksmodul” and its inflections. Exact API readback confirmed all 46. One already-reviewed row could not be edited: Transifex returned `permission_denied` because the row is reviewed.
- Corrected 67 website strings for terminology, grammar, technical descriptions, consistency and meaning. Exact API readback confirmed each edited string.
- The 2019 competition entry and 10 other long website instruction strings were reviewed; 5 were corrected and 6 needed no change. The remaining 11 long strings are mainly past competition descriptions and still need full review.

## Review tools and terminology

- Applied `swedish-foss-terminology` and the local Hunspell guidance that uses “insticksmodul” for *plugin*.
- Added `insticksmodul` with noun inflection to both checked-in `hunspell-sv` dictionaries and added its forms to `test-words.txt`; Hunspell now accepts `insticksmodul`, `insticksmodulen`, `insticksmoduler` and `insticksmodulerna`.
- Ran `sv-lang` on edited terminology rows. Its naturalness score was 10/10; the automated writing-rule output includes HTML/code spacing false positives that need contextual review.
- Checked the local TM snapshot for LMMS-specific TMX or prior LMMS review work; none was present. No unrelated TM was changed.

The full API snapshots, row-level receipts, review scripts and progress files are stored in this directory. The reviewed changes and checkpoint are backed up under `yeager/translations/Transifex/2026-12-08/lmms/`.
