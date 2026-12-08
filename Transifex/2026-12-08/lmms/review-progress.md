# LMMS — Transifex review checkpoint (2026-12-08)

## Scope and status

- Main application (`lmms`): 3,048 Swedish rows. At initial inventory 19 were marked reviewed on Transifex and 3,029 were unreviewed. A terminology pass corrected 46 editable rows; 1 additional row was locked because it is already reviewed. Full linguistic review of the main resource remains outstanding.
- Active website (`lmms.io`): all 205 rows have now been reviewed line by line, including all 22 long strings. Attempting to set the Transifex `reviewed` flag returned HTTP 403 `permission_denied`; the API leaves those flags unset.
- Archived website resource (`lmms.io.pot`): 165 rows were marked reviewed, but 3 translations are empty and remain to be checked.
- Cataclysm is paused at the user's request.

## Changes saved to Transifex

- Updated 46 main-resource strings that translated English “plugin”/“plug-in” as “tillägg” or “plugin”, using the accepted term “insticksmodul” and its inflections. Exact API readback confirmed all 46. One already-reviewed row could not be edited: Transifex returned `permission_denied` because the row is reviewed.
- Corrected 79 website strings for terminology, grammar, technical descriptions, consistency and meaning. Exact API readback confirmed each edited string.
- Reviewed all 22 long website strings line by line; 12 were corrected and 10 needed no change. The competition entries preserve the dates, judge names, links, eligibility rules and outcomes.

## Review tools and terminology

- Applied `swedish-foss-terminology` and the local Hunspell guidance that uses “insticksmodul” for *plugin*.
- Added `insticksmodul` with noun inflection to both checked-in `hunspell-sv` dictionaries and added its forms to `test-words.txt`; Hunspell now accepts `insticksmodul`, `insticksmodulen`, `insticksmoduler` and `insticksmodulerna`.
- Ran `sv-lang` on edited terminology rows. Its naturalness score was 10/10; the automated writing-rule output includes HTML/code spacing false positives that need contextual review.
- Checked the local TM snapshot for LMMS-specific TMX or prior LMMS review work; none was present. No unrelated TM was changed.

The full API snapshots, row-level receipts, review scripts and progress files are stored in this directory. The reviewed changes and checkpoint are backed up under `yeager/translations/Transifex/2026-12-08/lmms/`.


## Main LMMS application checkpoint

- Fresh Transifex snapshot still contains 3,048 rows, with no added or removed IDs and no empty translations. Nineteen rows are marked reviewed/finalized by Transifex; 3,029 remain unreviewed.
- Reviewed the first 80 source/translation rows in order. Corrected three unreviewed strings: the language-help message, the scale label “Enigmatic” → “Enigmatisk”, and “Jap in sen” → “Japansk In Sen”. All three exact values were read back through the API.
- Found a clear issue in the already-reviewed “Contributors ordered by number of commits” row. The existing translation says “mängd bidrag”; the accurate suggestion is “antal incheckningar”. The API rejected the edit because the row is reviewed, so the existing text remains unchanged.
- `sv-lang` rated the edited text 10/10 for naturalness. Hunspell flagged only the proper name LMMS. Chord symbols and named scales were checked in context; notation such as `sus2` and `Maj7` is intentionally preserved.
- The full line-by-line review of the 3,048-row main resource is still in progress.
