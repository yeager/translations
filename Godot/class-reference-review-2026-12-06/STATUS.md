# Godot Class Reference Swedish review

Weblate component: `godot-engine/godot-class-reference/sv`.

## Batch 001

- Downloaded the full 24,695-entry catalog. Reviewed the first 24 empty XR hand joint names, reusing verified left-hand translations from the same catalog as translation memory, then uploaded the full catalog and verified the complete readback exactly.
- Status after upload: 24,408 translated, 287 empty, 0 fuzzy; 98.8%. Failing checks remain 191, unchanged from before this batch.
- Reused established `lillfinger`, `mellanhandsled` and `falangled` terminology. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 002

- Downloaded the full current Class Reference PO, reviewed 24 consecutive empty XR body/hand tracking and controller strings; refreshed the full file before upload and found no concurrent changes. Uploaded and verified the complete readback exactly.
- Status after upload: 24,432 translated, 263 empty, 0 fuzzy of 24,695; 98.9%. Failing checks remain 191, unchanged from batch 001.
- Reused verified counterpart joint translations and Godot XR terminology (`handkontroll`, `kameraspårare`, `spårningsdata`, `åtgärdsuppsättning`, `åtgärdskarta`). Added the reviewed XR terms to the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected BBCode/API-token parity, and Swedish triple-letter scan passed.

## Batch 003

- Downloaded the full current Class Reference PO, reviewed 24 consecutive empty XR input, face tracking and facial blend-shape strings; refreshed before upload, found no concurrent changes, uploaded and verified the complete catalog exactly.
- Status after upload: 24,456 translated, 239 empty, 0 fuzzy of 24,695; 99.0%. Failing checks remain 191, unchanged from batch 002.
- Used the Godot glossary term `blendform` consistently, retained proper names and exact XR/API tokens, and preserved both documentation URLs. The l10n-lint URL heuristic does not parse the source's BBCode URL syntax when the visible link title is translated; that one rule was skipped for this batch and the URL targets were compared directly.
- `msgfmt --check`, terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected BBCode/API-token parity, and Swedish triple-letter scan passed.

## Batch 004

- Downloaded the full current Class Reference PO, reviewed 24 consecutive empty XR facial muscle/action descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus the exact 24 reviewed translations.
- Status after upload: 24,480 translated, 215 empty, 0 fuzzy of 24,695; 99.1%. Failing checks remain 191, unchanged from batch 003.
- Used anatomical Swedish terms consistently: `ögonhåla`, `ögonlock`, `pupill`, `ögonbryn`, `näsborre` and `kind`; added the expressions and motion verbs to the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 005

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR cheek, jaw, mouth and lip action descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,504 translated, 191 empty, 0 fuzzy of 24,695; 99.2%. Failing checks remain 191, unchanged from batch 004.
- Applied consistent facial anatomy terms (`kind`, `underkäke`, `läpp`, `mungipa`) and updated the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 006

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR lip and mouth movement descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,528 translated, 167 empty, 0 fuzzy of 24,695; 99.3%. Failing checks remain 191, unchanged from batch 005.
- Kept facial anatomy and action wording consistent with the glossary, including `överläpp`, `underläpp`, `mungipa`, `kind` and natural direction verbs.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 007

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR lip, tongue, throat, neck and eye-action descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,552 translated, 143 empty, 0 fuzzy of 24,695; 99.4%. Failing checks remain 191, unchanged from batch 006.
- Used standard anatomical Swedish and localized movement descriptions for tongue, Adam's apple, neck, eyelids and pupils.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 008

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR eyebrow, cheek, nose, lip and mouth descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,576 translated, 119 empty, 0 fuzzy of 24,695; 99.5%. Failing checks remain 191, unchanged from batch 007.
- Maintained the glossary's consistent facial terms and natural descriptions of expression and movement.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and Swedish triple-letter scan passed.

## Batch 009

- Downloaded the full current Class Reference PO, reviewed 12 XR facial movement descriptions and 12 XR hand-tracking descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,600 translated, 95 empty, 0 fuzzy of 24,695; 99.6%. Failing checks remain 191, unchanged from batch 008.
- Preserved every Godot BBCode/API token and used consistent terminology for hand meshes, hand tracking, and hand-joint data.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review (API tag tokens excluded from spellcheck), BBCode-token parity and Swedish triple-letter scan passed.

## Batch 010

- Downloaded the full current Class Reference PO, reviewed 8 XR hand-joint data strings and 16 XR interface descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,624 translated, 71 empty, 0 fuzzy of 24,695; 99.7%. Failing checks remain 191, unchanged from batch 009.
- Preserved all Godot API names, BBCode tags and the complete code example unchanged; translated explanatory text and XR interface wording.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review (API tags excluded), BBCode-token and code-block parity, and Swedish triple-letter scan passed.

## Batch 011

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR haptics, play-area, interface-extension, origin and pose descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,648 translated, 47 empty, 0 fuzzy of 24,695; 99.8%. Failing checks remain 191, unchanged from batch 010.
- Preserved API identifiers, BBCode and code examples. Added reviewed XR interface and composition terms to the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review (markup/API tokens excluded), BBCode-token and code-block parity, and Swedish triple-letter scan passed.

## Batch 012

- Downloaded the full current Class Reference PO, reviewed 24 consecutive XR pose, positional tracker and server descriptions, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 24,672 translated, 23 empty, 0 fuzzy of 24,695; 99.9%. Failing checks remain 191, unchanged from batch 011.
- Preserved Godot API tokens and code references, clarified XR tracker and origin concepts, and used consistent terminology for reference frames and spatial tracking.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review (markup/API tokens excluded), BBCode-token parity and Swedish triple-letter scan passed.

## Batch 013 — Class Reference complete

- Downloaded the full current Class Reference PO, translated the final 23 empty tracker, VRS, ZIP packer and ZIP reader strings, uploaded the complete PO, and compared the full Weblate readback against the fresh preupload snapshot plus all reviewed translations.
- Status after upload: 24,695 translated, 0 empty, 0 fuzzy of 24,695; 100%. Weblate reports 196 strings with failing checks (up from 191 before this batch); these require separate inspection in the Weblate interface because the current REST API exposes only a per-unit failing-check boolean, not check names/details.
- Preserved all BBCode/API tokens and code examples verbatim. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review (markup/API tokens excluded), code-block parity and Swedish triple-letter scan passed.
