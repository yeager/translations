# Godot Swedish localization review — 2026-12-04

## Scope and source snapshots

Godot's official translation workflow covers the editor interface, editor properties, class reference, and online documentation. Godot maintainers request translation changes through Hosted Weblate; direct translation PRs to the source repositories are not accepted.

Counts below come from full GitHub PO snapshots, parsed with support for PO continuation strings. The documentation snapshot is from the Godot docs localization 4.x branch, with POT creation date 2026-12-03; the other component snapshots were fetched on 2026-12-04. These figures are not live Weblate percentages. The Weblate site and API are currently unreachable from this session (`ERR_CONNECTION_REFUSED` in the browser and `Network is unreachable` from the process environment).

| Component | Entries | Non-empty Swedish targets | Empty targets | Fuzzy |
|---|---:|---:|---:|---:|
| Editor interface (`godot`) | 6,583 | 6,559 | 24 | 0 |
| Editor properties (`godot-properties`) | 4,461 | 4,461 | 0 | 0 |
| Class reference (`godot-class-reference`) | 24,695 | 11,681 | 13,014 | 2 |
| Online documentation (`godot-docs`, 2026-12-03 snapshot) | 29,722 | 16,091 | 13,631 | 54 |
| **Snapshot total** | **65,461** | **38,792** | **26,669** | — |

After local review, the four candidate catalogs contain 39,629 non-empty targets and 25,832 empty targets; 56 entries remain fuzzy. These are local candidates, not live service totals. Class-reference batches 012–013 add 13 reviewed translations beyond the earlier total; batch 018 adds eight more.

The repository snapshots therefore do not support claiming that all of Godot is 100% complete. The older local Weblate status note from 2026-11-15 only described the editor component and is not current proof of whole-project coverage.

## Editor interface (`godot`)

Reviewed `godotengine/godot-editor-l10n/editor/sv.po` (GitHub blob `55aef8073854bfb8a8809e6b9ee69e537e2c548f`). Eight corrections are prepared in `editor-sv.patch`; the complete candidate catalog is `editor-sv.po`:

- `Cyclic link detected`: “Cyklist länk upptäckt” → “Cyklisk länk upptäckt” (supported by the FOSS term bank and Swedish TM).
- `Play Mode`: “Uppspelninsläge” → “Uppspelningsläge” (supported by the FOSS term bank; TM suggests “Spelläge”).
- `Patrons`: “Patroner” → “Bidragsgivare” (Godot credits/about context; supported by the FOSS term bank and Weblate TM).
- `Rename Animation: %s`: restore the source colon.
- `Invalid inherited parent name or path.`: remove the space before the final period.
- `Add Group Port`: standardize “grupp-port” with the four related group-port commands in the same catalog.
- Two `texture coordinates` strings: correct “texturkooordinaterna” to “texturkoordinaterna”.

Validation: `msgfmt --check` passes. `l10n-lint` checked all 6,583 entries, with 0 errors and 18 remaining warnings (down from 22). The remaining signals include compact zoom percentages, identical Swedish plural forms, xcodebuild capitalization, and quote style; they require context or project-owner confirmation before further edits. `svlang skrivregler` reports no findings. Hunspell unknown-word output is dominated by Godot/API identifiers and established graphics, build, and engine terminology. No dictionary changes were made.

## Editor properties (`godot-properties`)

The catalog has 4,461 entries and no empty or fuzzy targets. One existing target is malformed: `Disable Raw Event Bulk Processing` contains the English source, an arrow, and Swedish text. A cleaned target, “Inaktivera batchbearbetning av råhändelser”, is prepared in `properties-sv.patch`; the wording follows the term bank's `Batch Processing` → `Batchbearbetning` entry. The full candidate file is `properties-sv.po`.

Validation: `msgfmt --check` passes; `l10n-lint` reports 0 errors and 1 unrelated length-ratio warning (`Ring Sides`). `svlang skrivregler` reports 0 rules; `svlang check` surfaces 782 rare words for contextual review, not 782 confirmed spelling errors. Hunspell unknowns are predominantly technical and product terms. No Hunspell dictionary changes were needed.

## Remaining work

The class-reference source snapshot had 13,014 empty targets; 523 reviewed translations in the candidate reduce this to 12,491. The 2026-12-03 online documentation snapshot has 13,631 empty targets and 54 fuzzy entries; reviewed batches 003–011 add 314 translations for formerly empty strings. These entries still need translation or fuzzy review; the empty strings cannot be safely filled from general translation memory alone. The prepared editor and properties changes have not been submitted because Hosted Weblate is unreachable. Godot-wide 100% completion is not achieved or verified.

## Class-reference translation batch 001

A first local suggestion batch covers three short empty descriptions in `@GDScript` and `@GlobalScope` (the two `JSON.to_native`/`JSON.from_native` replacement hints and the `NativeMenu` singleton note). See `class-reference-batch-001.po`. These are proposals only; they have not been uploaded.

Validation: `msgfmt --check` passes, and `l10n-lint` checked 3 entries with 0 errors and 0 warnings. `svlang skrivregler` reports no writing-rule findings; its rare-word signals and Hunspell's unknown words are API names (`JSON.to_native`, `Object.get_property_list`, `NativeMenu`, `macOS`) or the technical term “singleton”. The available TM and FOSS term bank had no directly matching contextual entries, so no dictionary updates were justified.

## Class-reference translation batch 002

Five short empty `@GlobalScope` descriptions are prepared in `class-reference-batch-002.po`: the `EditorInterface` and `GDScriptLanguageProtocol` singleton notes, plus the Back, Forward, and Refresh key descriptions. Existing Godot terminology was followed for editor builds and API names. No exact TM matches or term-bank entries were found for these strings.

Validation: `msgfmt --check` passes, and `l10n-lint` checked 5 entries with 0 errors and 0 warnings. `svlang skrivregler` reports 0 findings; rare-word signals and Hunspell unknowns are the API names and the technical term “singleton”.

## Documentation translation batch 001

Five short empty documentation strings are prepared in `documentation-batch-001.po`: GDScript symbol renaming, regular expressions, fuzzy search, right-to-left UI mirroring, and the official SCons/CMake bindings. Sphinx `:ref:` markup and API/product names were kept intact. No exact TM matches or term-bank entries were found for these full strings.

Validation: `msgfmt --check` passes, and `l10n-lint` checked 5 entries with 0 errors and 0 warnings. `svlang skrivregler` reports 0 findings; Hunspell and svlang rare-word signals are markup tokens and API/build-system names. No dictionary changes were needed.

## Class-reference keyboard and animation batch

`class-reference-keyboard-keys-001.po` contains 34 locally prepared translations: the remaining keyboard-character descriptions under `@GlobalScope` plus one `AnimationNodeTimeSeek` behavior description. Source records were read from the current `classes/sv.po` snapshot and were empty there.

Validation: `msgfmt --check` passes, and `l10n-lint` checked all 34 entries with 0 errors and 0 warnings. `svlang skrivregler` reports 0 findings. Hunspell and svlang rare-word signals are markup/code tokens and “cirkumflextecken”; the latter is a domain term and was not added to the general dictionary. These suggestions remain local because the Weblate API is still unreachable.

## Documentation batch 002

Six additional empty documentation summaries are prepared in `documentation-batch-002.po`: common math helpers, touchscreen control nodes, automatic sizing for `Label`/`RichTextLabel`, audio theme items, built-in scripts, and C# scripts. The source records were verified empty in the current `godot-docs-l10n` 4.x Swedish PO. Godot editor terminology confirms `Theme items` → `temaposter`, used in “Ljudtemaposter”. No exact full-string TM or term-bank matches were found.

Validation: `msgfmt --check` passes, and `l10n-lint` checked 6 entries with 0 errors and 0 warnings. `svlang skrivregler` reports 0 findings; spell-check signals are Godot class names, a technical compound, Sphinx markup, and C# syntax. No Hunspell dictionary changes were made.

## Whole class-reference catalog review and correction candidate

The complete synced class-reference PO was reviewed with `l10n-lint`, `svlang` writing rules and rare-word checks, Hunspell signals, the available Swedish TM, and the Swedish FOSS terminology resources. The catalog contains 24,695 entries, including 13,014 empty translations in the source snapshot. A local candidate now includes 133 context-checked translations for previously empty entries and 10 corrections to clearly truncated or unrelated existing targets; these reduce empty targets to 12,971. The review corrections are in `class-reference-fixes-001.po`; earlier short-string batches remain separate.

The full candidate passes `msgfmt --check`. On the 24,695-entry candidate, `l10n-lint` reports 0 errors and 31 warnings when the expected missing-translation findings are excluded; the warning count was 31 at initial review and is now 36; signals include URL preservation affected by BBCode, fuzzy entries, punctuation, and code-sample checks. `svlang skrivregler` reports no writing-rule findings when compound and spelling rules are left to their dedicated reviewers. `svlang check` flags thousands of rare tokens because the catalog contains API identifiers, markup, code, and technical vocabulary; those are not treated as spelling errors. Hunspell signals were likewise filtered as API/markup or technical terms. No TM, terminology-bank, or dictionary changes were justified by these findings.

The candidate and correction PO are local review artifacts only. Hosted Weblate remains inaccessible, so none of these catalog changes has been submitted.


## Current documentation catalog review

The full current documentation PO was fetched from `godotengine/godot-docs-l10n` branch `4.x` (blob `0cbe56af43629d3faa800ffe4a30972a38784670`; POT creation date 2026-12-03) and validated with `msgfmt --check`. It has 29,722 entries, 16,091 non-empty Swedish targets, 13,631 empty targets, and 54 fuzzy entries. The earlier 860-ID proposal set has now been superseded upstream: all 860 source IDs are already translated; 855 match those older proposals exactly, and five use a different translation. No stale proposals were applied. The earlier `documentation-batch-001.po` and `documentation-batch-002.po` also refer to strings that are now translated and must be treated as historical suggestions.

A fresh whole-catalog review found 13 clear language/grammar issues, prepared in `documentation-fixes-001.po`, plus 38 translations of empty entries in `documentation-batch-003.po`. These are followed by 53 translations in batch 004, 30 in batch 005, 42 in batch 006, 44 in batch 007, 35 in batch 008, 27 in batch 009, and 35 in batch 010. The full `documentation-sv-candidate.po` now has 16,405 non-empty targets and 13,317 empty targets. These cover repeated words, awkward duplicate prepositions, a repeated-word sentence, an incomplete grammar around iOS archive/framework types, the camera near-plane term, and a box-collision sentence. The whole-catalog `svlang` rule scan flagged `vägggeometri` for three g in a row; the sentence is now rewritten to avoid that compound. The two remaining `xxxhdpi` signals are Android density identifiers, not Swedish words. A `current` false-friend alert is a false positive because the source says “current camera mode” and the translation says “aktuella kameraläget”. Several repeated API/content terms are intentional.

The full candidate and correction batches pass `msgfmt --check`. The correction batch passes `l10n-lint` (0 errors, 0 warnings) and full `svlang skrivregler`; `svlang check` scores it 10/10 for naturalness and flags rare technical/API terms for human review. The 38-entry batch also passes `l10n-lint` (0 errors, 0 warnings) and `svlang skrivregler`; its `svlang check` score is 10/10, with rare tokens limited to Godot, CI, libdecor, shaders, and the domain term “ljudköer”. Hunspell-sv flags only those proper/technical terms and “ljudköer”. The complete candidate passes `msgfmt --check`; full-catalog `l10n-lint` reported 0 errors and 241 warnings before batch 004; after batches 004–006, the full candidate reports 0 errors and 244 warnings when excluding intentional empty-target findings and the known false-positive Python-format check on a LaTeX formula. Remaining signals include 54 fuzzy entries, punctuation/capitalization, source-equals-translation, and percent formatting; they still need contextual review. The initial full-catalog `svlang skrivregler` run reported three findings; the Swedish compound has been rewritten, leaving only two `xxxhdpi` identifiers. New and corrected batches pass the full rules. A separate scan finds no triple identical letters in Swedish prose; remaining matches are the `SSS` and `IEEE` acronyms, ISO `YYYY` date patterns, shader/API identifiers, and hexadecimal values, which are kept exactly. `hunspell-sv` flags 6,096 unknown tokens across the four candidates after markup/code filtering, dominated by Godot/API identifiers, code, and technical vocabulary. The concrete errors `vägggeometri` and `texturkooordinaterna` were corrected; no dictionary changes were needed. All local correction packages remain unsubmitted because Hosted Weblate is unreachable.


## Documentation batch 004

`documentation-batch-004.po` adds 53 translations of short empty summaries and labels. It passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. Hunspell-sv signals technical terms such as `CharacterBody`, `Rect`, `RichTextLabel`, `WebAssembly`, and Godot vocabulary; these were reviewed in context and do not justify adding entries to the general dictionary. No triple-letter runs occur in Swedish prose.

## Documentation batch 005

`documentation-batch-005.po` adds 30 translations, mainly for documentation summaries and short API-change notes. It passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. API identifiers and markup were preserved. A source-equals-translation item is a class identifier and remains literal. The four candidate catalogs now contain 39,253 translated entries and 26,208 empty entries, with 56 fuzzy entries. The whole documentation candidate passes `msgfmt --check` and has 0 l10n-lint errors and 244 warnings after excluding empty-target findings and the LaTeX-format false positive.


## Documentation batch 006

`documentation-batch-006.po` adds 42 fresh translations for the Trail3D and LightmapGI guides. The full source snapshot was used to verify every source string, and the candidate was rebuilt from the corrected documentation catalog plus reviewed batches 003–005 before these new translations were applied. This avoids overwriting earlier suggestions and excludes any strings already translated in the candidate. The batch passes `msgfmt --check`, `svlang skrivregler`, and `l10n-lint` with `punctuation-mismatch` skipped because that rule treats Sphinx `:ref:` markup colons as sentence punctuation in three entries. Hunspell-sv was run on the batch; its unknown-word signals are Godot rendering terms and names reviewed in context. No Swedish prose contains three identical letters in a row. The documentation candidate now has 16,405 non-empty targets and 13,317 empty targets.


## Documentation batches 007–008

`documentation-batch-007.po` adds 44 translations for the Movie Maker documentation, including output formats, project settings, and shutdown behavior. `documentation-batch-008.po` adds 35 translations for resource importing and image formats. Both batches pass `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. Hunspell-sv was run on both batches; the unknown-word signals are product names, UI labels, and technical terms reviewed in context. Neither batch contains triple-identical letters in Swedish prose.


## Documentation batches 007–009

`documentation-batch-007.po` adds 44 translations for the Movie Maker documentation, including output formats, project settings, and shutdown behavior. `documentation-batch-008.po` adds 35 translations for resource importing and image formats. `documentation-batch-009.po` adds 27 translations for texture compression and mipmaps. Each batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. Hunspell-sv was run on each batch; unknown-word signals are product names, UI labels, and technical terms reviewed in context. None of the batches contains triple-identical letters in Swedish prose.


## Documentation batches 010

`documentation-batch-010.po` adds 35 translations about HDR processing, SVG import, and recommended texture sizes. It reuses Godot's existing Swedish wording for the editor-theme color setting and keeps format and menu identifiers intact. The batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. Hunspell-sv was run; remaining unknown words are technical terms, markup, and Godot UI names reviewed in context. The batch has no triple-identical letters in Swedish prose.


## Class-reference batch 003

`class-reference-batch-003.po` adds 10 GDScript math-function descriptions for hyperbolic functions, rounding, clamping, easing, error names, and exponentiation. The translations preserve Godot markup and executable examples. Hunspell-sv was used; unknown words are mathematical terms and API identifiers. The batch passes `msgfmt --check` and `svlang skrivregler`. `l10n-lint` reports 0 errors and 0 warnings after skipping `duplicate-words` and `url-preservation`, which falsely flag repeated BBCode `[code]` markers and the documented URL inside a BBCode link.


## Class-reference batch 004

`class-reference-batch-004.po` adds 10 GDScript core descriptions for assertions, Unicode character conversion, Variant conversion, call stacks, serialization, type checks, resource loading, and string length. Executable code samples and Godot markup are preserved. Swedish TM and terminology searches informed the technical language; Hunspell-sv was used and flagged only API/code tokens and technical compounds. The batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. It contains no triple-identical letters in Swedish prose.


## Class-reference batches 005–006

`class-reference-batch-005.po` adds 10 GDScript descriptions for debugging, range iteration, special numeric values, abstract classes, and exported properties. `class-reference-batch-006.po` adds 10 exported-property annotations for enums, file paths, easing, and 2D/3D layer flags. The flag terminology follows the Swedish FOSS term bank's `Flag field` → `Flaggfält`. Both batches pass `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`; Hunspell-sv was used and only flagged code tokens and technical terms. Neither batch contains triple-identical letters in Swedish prose.


## Class-reference batch 007

`class-reference-batch-007.po` adds 10 exported-property descriptions for global paths, multiline text, node paths, range constraints, stored properties, and subgroups. It follows the existing `Flaggfält` terminology for layer flags and preserves code examples and Godot identifiers. Hunspell-sv was run; remaining unknowns are markup or option names. The batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. It contains no triple-identical letters in Swedish prose.


## Class-reference batch 008

`class-reference-batch-008.po` adds 10 GDScript annotation descriptions for tool buttons, custom icons, `@onready`, RPC calls, static unloading, tool scripts, warning controls, and global scope. Swedish TM and terminology searches informed the wording. Hunspell-sv was used; unknown tokens are API names, code labels, and networking terms reviewed in context. The batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. It contains no triple-identical letters in Swedish prose.


## Class-reference batch 009

`class-reference-batch-009.po` adds 10 GDScript math-function descriptions for rounding, modulo, instance lookup, finite-number checks, equality, and interpolation. It preserves all code examples and Godot identifiers. Hunspell-sv was used; unknown tokens are math terms and API identifiers. The batch passes `msgfmt --check`, `svlang skrivregler`, and `l10n-lint` with `number-range-dash` and `cross-newline-duplicate` skipped because those checks misread numeric values and identifiers in unchanged code examples. No triple-identical letters occur in Swedish prose. The whole class-reference candidate passes `msgfmt --check`; full l10n-lint reports 0 errors and 40 warnings when missing-translation and Python-format checks are excluded.


## Class-reference batch 010

`class-reference-batch-010.po` adds 10 GDScript core descriptions for printing, OS-terminal output, error and warning messages, and random-number generation. It preserves GDScript/C# examples and API identifiers. Hunspell-sv was run; there were no unknown words after code and markup were filtered. Swedish prose contains no triple-identical letters. The batch passes `msgfmt --check`, `l10n-lint` (0 errors, 0 warnings), and `svlang skrivregler`. A terminology review also corrected awkward wording in the RPC description in batch 008; that batch still passes lint and writing rules.


## Class-reference batch 011

`class-reference-batch-011.po` adds 10 GDScript descriptions for normal distribution, remapping, RID creation, angle rotation, rounding, sign values, and smoothstep interpolation. It preserves math and API identifiers. Hunspell-sv was used; unknowns are technical terms or markup tokens. The batch passes `msgfmt --check` and `svlang skrivregler`. `l10n-lint` reports 0 errors and 0 warnings with `url-preservation` skipped because its parser incorrectly includes BBCode link labels in URL matching. A soft hyphen was removed from “Vrider” during review. The batch contains no triple-identical letters in Swedish prose.


## Class-reference batches 012–013 and catalogue-wide spelling scan

Batches 012–013 add 13 reviewed translations for snapped/square-root/type conversion, weak references, and wrap functions. Existing Swedish TM and FOSS terminology were checked; the term bank supports “svag referens” and “slå runt” for the relevant concepts. Both batches pass `msgfmt --check` and `svlang skrivregler`; Hunspell-sv reports no unknown prose words. Batch 012 passes l10n-lint with 0 errors and 0 warnings. Batch 013 has 0 errors and one punctuation warning: its colon detector flags the weak-reference source despite no matching colon in the source prose, so this is a parser false positive.

A complete prose-only scan of all four candidate catalogs (39,341 active translated target values, including plural forms) found no triple-identical consonants. `svlang skrivregler` also reports no findings on the extracted Swedish prose. The earlier `vägggeometri` report was correctly flagged by svlang and Hunspell when checked directly; it was absent from these current four candidate files. A full `l10n-lint` pass over 65,461 entries, excluding intentional missing targets and Python-format false positives, reports 0 errors and 303 warnings; these signals still require item-by-item review. Hunspell-sv surfaced 1,301 unique unknown tokens across the full prose scan, mostly compounds and Godot-specific terms requiring contextual review; they were not added to the dictionary.


## Hunspell-sv dictionary triple-consonant audit

A repeat scan of the current primary and expanded dictionaries found 35 and 23 entries, respectively, containing a run of three identical letters. Hunspell accepts 28 and 19 of those forms. The accepted forms include acronyms and product identifiers, expressive spellings, and proper names; the scan also found several spelling errors. Corrected the eight number compounds (`...etttusen`), address-tracking compounds, and `processstatus` in both dictionaries. The first spelling of `hörnpinnnod` was normalized to `hörnpinnod` in the primary dictionary. Added regression coverage for the reviewed number and address compounds and `processtatus`; all 23 Hunspell tests pass. No broad ban was added because the scan also finds names, identifiers and expressive forms, and ISOF R01 governs consonants at compound boundaries rather than every repeated character sequence. The expanded list retains legitimate proper names and identifiers with repeated letters; raw text hits are not automatically spelling errors.


## Class-reference batch 014

`class-reference-batch-014.po` adds seven translations for Euler rotation orders and the iPad on-screen-keyboard key. TM and terminology checks use the established “Euler-vinklar” term. `msgfmt --check`, l10n-lint (0 errors, 0 warnings), svlang and Hunspell-sv review were completed; the two Hunspell reports were hyphen-boundary fragments (“-axlarna”, “-ordningen”) and are valid words in context. The batch has no triple-identical consonants.


## Class-reference batch 015

`class-reference-batch-015.po` adds eight translations for keyboard bitmasks, key-location matching, SDL controller buttons, and MIDI note messages. The terminology bank supports “bitmask”, “modifierartangent”, and “handkontroll”; the target avoids an unrecognized compound for the modifier-key description. The batch passes `msgfmt --check`, l10n-lint (0 errors, 0 warnings), and `svlang skrivregler`. Hunspell-sv’s sole unknown is “Steam”, retained as part of the controller product name. No triple-identical consonants occur in the Swedish prose.


## Class-reference batch 016

`class-reference-batch-016.po` adds eight translations for MIDI note, pressure, controller, instrument, pitch-bend, SysEx, and timing messages. TM searches informed “pitch bend”; the FOSS term bank was also reviewed. `msgfmt --check` and `svlang skrivregler` pass. l10n-lint passes with `url-preservation` skipped because it incorrectly treats BBCode link text appended to the documented URL as part of the URL; the URL itself is preserved. Hunspell-sv flags only MIDI terms and abbreviations (`aftertouch`, `pitch bend`, `SysEx`) reviewed in context. The prose contains no triple-identical consonants.


## Class-reference batch 017

`class-reference-batch-017.po` adds ten translations for MIDI song position/select/timing and transport messages, plus the `[enum Error]` return description. TM and terminology searches informed “standardutmatningen”. The batch passes `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler`, and Hunspell-sv after replacing an unfamiliar compound. It contains no triple-identical consonants.


## Class-reference batch 018

`class-reference-batch-018.po` adds eight descriptions for property hints: range, enumerated values, curve editing, linked vector components, and bitmasks, plus the no-hint suffix behavior and printer error. Wording now uses “texten” and “ledtext” without forming “ledtextsträng”; angle wording is “vinklar angivna i radianer”. The batch passes `msgfmt --check`, l10n-lint (0 errors, 0 warnings; one informational number-format note comes from numeric examples), and `svlang skrivregler`. The candidate class reference now has 11,891 non-empty translations and 12,804 empty targets.


## Class-reference batch 019

`class-reference-batch-019.po` adds 23 concise descriptions of property usage flags, collision-avoidance layers, node-path hints, pointer and bitfield types, stored object values, and signed/unsigned integer bounds. The phrasing “lager som styr kollisionsundvikande” follows Swedish TM usage and avoids an unrecognized compound. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and Hunspell-sv (only `GDExtension` and the code token `null`, retained as source terms). The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 020

`class-reference-batch-020.po` adds 19 AABB descriptions for the 3D bounding-box type, constructors, dimensions, axes, support point, volume/surface checks, plane relation, and equality. Code and API markup are preserved. Terminology was checked against the local Swedish TM and FOSS bank, including “begränsningslåda” and collision terms. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and Hunspell-sv (no unknown prose words). The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 021

`class-reference-batch-021.po` adds 14 AABB descriptions for negative-size normalization, complete enclosure, point-based expansion, growth and shrinking, point containment, intersection and overlap, ray/segment intersection, approximate equality, finite values, enclosing boxes, and inverse transforms. The GDScript and C# examples remain byte-for-byte unchanged. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and Hunspell-sv (no unknown Swedish prose words; “Godot” and “ortonormal” were reviewed as a product name and geometry term). The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 022

`class-reference-batch-022.po` adds 20 concise AcceptDialog and AccessibilityServer descriptions covering dialog labels, button dimensions and signals, accessibility elements, window/application-facing features, radio groups, colors, checked state, descriptions, and error-message relations. Five entries involving Braille labels, active-descendant relation and platform-specific implementation were held back for more context rather than guessed. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and Hunspell-sv (no unknown Swedish prose words). The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 023

`class-reference-batch-023.po` adds 33 concise AccessibilityServer strings for element flags, focus, colors, relationships, list and tree states, numeric values, text attributes and selection, scroll ranges, keyboard shortcuts, links, and roles. Local TM and FOSS terminology were checked for “rullningslist” and “verktygstips”. Five complex or platform-specific strings remain empty for more context. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown prose words), and a scan confirms no three identical letters in the Swedish targets. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 024

`class-reference-batch-024.po` adds 47 AccessibilityServer role labels for dialogs, media, controls, tables, lists, trees, tabs, menus, windows, and text elements. Terminology was checked against local Swedish TM and FOSS entries, including “behållare”, “flikrad”, “rullningslist”, and “verktygstips”. Ambiguous technical compounds were rewritten in plain Swedish. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown prose words), and no three-identical-letter sequence in the Swedish targets. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 025

`class-reference-batch-025.po` adds 37 accessibility states and actions for popups, item visibility and selection, focus, text editing, and scrolling. It preserves enum/API markup and argument types. `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and a triple-letter scan pass. Hunspell-sv reports only `end` from the preserved code key `end_element`, not Swedish prose. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 026

`class-reference-batch-026.po` adds 11 descriptions for live-region announcement timing, scroll amount, and preferred scroll alignment. The wording distinguishes suppressed, deferred, and immediate announcements. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown words), and no three-identical-letter sequences. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 027

`class-reference-batch-027.po` adds six AESContext translations for raw-data encryption/decryption, supported modes, IV state, and the empty byte-array result. The AES class prose is translated while its GDScript and C# examples remain unchanged. Local TM and FOSS terminology support “kryptering” and “dekryptering”; CBC is kept as the standard mode identifier. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), and a scan finds no three-identical-letter sequence. Hunspell signals only preserved technical acronyms/code tokens (AES, AES-ECB/AES-CBC, CBC, and English identifiers in the unchanged examples). The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 028

`class-reference-batch-028.po` adds 15 `@GlobalScope` property-usage descriptions covering object IDs, automatic property updates, checkbox groups, raw file paths, audio buses, node paths, resource creation and saving, animation keys, project settings, export secrets, default usage, abstract methods, and `PackedVector4Array`. The terminology review found the TM-supported term “filväg”; existing Godot terms and identifiers are preserved. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (only `GDScript` and the code-key fragment `only`), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 029

`class-reference-batch-029.po` adds 13 translations for `AimModifier3D`, `AnimatableBody2D` and `AnimatableBody3D`, plus the physics troubleshooting heading. The TM supports “viloposition” for rest pose; Euler terms and API references are preserved. A Hunspell unknown compound, “framåtvektorn”, was rewritten as “vektorn som pekar framåt”. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after code literals were excluded), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 030

`class-reference-batch-030.po` adds 12 entries for `AnimatedSprite2D` and `Animation`: frame/progress handling, centered textures, animation completion, track and marker operations, and optimization. The GDScript example was kept unchanged. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after code and API markup were excluded), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 031

`class-reference-batch-031.po` adds nine `Animation` entries for interpolated 3D position, rotation and scale, loop interpolation, track paths, generic value interpolation, capture tracks, and timeline loop behavior. API names and code literals are preserved. The termbank confirms “interpolering”; “nodsökväg” was rephrased as “sökväg i scenträdet till en nod” after Hunspell rejected the compound. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after inline code was removed), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 032

`class-reference-batch-032.po` adds 13 animation and animation-node descriptions for interpolation algorithms, blend forms, input animations, custom timelines, and playback timing. The `Animation` overview was translated around its unchanged GDScript and C# examples. Interpolation terminology follows the local termbank; the proper name Akima remains as the sole Hunspell unknown in the prose. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (only `Akima`, a method name), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 033

`class-reference-batch-033.po` adds four entries for animation key lookup and GLTFAnimation metadata. The key-search translation distinguishes nearest, approximate and exact search modes, based on the official Godot API documentation; the GLTF terms retain their API names. Validation: `msgfmt --check`, l10n-lint (0 errors, 0 warnings), `svlang skrivregler` (no findings), Hunspell-sv (only the technical form `glTF-filen`), and no three-identical-letter sequence. The class-reference candidate now has 12,144 non-empty targets and 12,551 empty targets.


## Class-reference batch 034

`class-reference-batch-034.po` adds nine `AnimationNode` descriptions for the base class, virtual methods and parameter handling. Unrecognized technical compounds were rephrased as plain Swedish; Godot API names and code markup remain intact. Validation: `msgfmt --check`, l10n-lint (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. At this batch, the class-reference candidate had 12,153 non-empty targets and 12,542 empty targets; all four candidates had 39,578 non-empty targets and 25,883 empty targets.


## Class-reference batch 035

`class-reference-batch-035.po` adds 12 descriptions for [AnimationNodeBlendTree], including child nodes, node management, positions and the default output node. API references and the `output` identifier remain intact. Validation: `msgfmt --check`, l10n-lint (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. At this batch, the class-reference candidate had 12,165 non-empty targets and 12,530 empty targets; all four candidates had 39,590 non-empty targets and 25,871 empty targets.


## Class-reference batch 036

`class-reference-batch-036.po` adds 14 translations for `AnimationNodeBlendSpace1D` and corrects three existing targets: the index lookup, point-name lookup and replacement-property name. The source markers and code examples remain intact. Validation: `msgfmt --check`, l10n-lint (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. The candidate class reference now has 12,179 non-empty targets and 12,516 empty targets; the four local candidates together have 39,604 non-empty targets and 25,857 empty targets.


## Class-reference batch 037

`class-reference-batch-037.po` adds four entries for the 2D animation blend space, including its resource overview, adjacent nodes and point creation. The shared TPS-demo title is translated in the candidate as well. Validation: `msgfmt --check`, l10n-lint (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. The candidate class reference now has 12,183 non-empty targets and 12,512 empty targets; the four local candidates together have 39,608 non-empty targets and 25,853 empty targets.


## Class-reference batch 038

`class-reference-batch-038.po` adds 12 `AnimationPlayer` entries for the class overview, queued transitions, callback modes, root path and playback start. Code examples and API markers remain intact. Validation: `msgfmt --check`, l10n-lint (0 warnings; one informational boundary note in the overview), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. The candidate class reference now has 12,195 non-empty targets and 12,500 empty targets; the four local candidates together have 39,620 non-empty targets and 25,841 empty targets.


## Class-reference batch 039

`class-reference-batch-039.po` adds nine `AnimationPlayer` entries for reverse playback, bounded sections, capture, queueing and seeking. Timing behavior and code samples remain explicit. Validation: `msgfmt --check`, l10n-lint (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown Swedish prose words after markup and code identifiers were excluded), and no triple-identical letters. The candidate class reference now has 12,204 non-empty targets and 12,491 empty targets; the four local candidates together have 39,629 non-empty targets and 25,832 empty targets.


## Class-reference batch 040

`class-reference-batch-040.po` adds 20 locally reviewed translations from a fresh full-file download. It covers animation markers, stream-independent animation descriptions, physics processing and AnimationRootNode methods. The whole PO was uploaded through the Weblate API with translated-string replacement enabled; a new full download verified all 20 strings. Validation: `msgfmt --check`, `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only approved Godot terms such as “animeringsnod” flagged), and no triple-identical Swedish prose letters.

## Class-reference batch 041

`class-reference-batch-041.po` corrects 30 existing strings that incorrectly reused “Returnerar sinus av parametern.” The edits are based on the source descriptions and checked against the existing Godot Swedish terminology. The whole PO was uploaded through the Weblate API and verified by a new full download. Validation: `msgfmt --check`, `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (flags only project terms/compounds such as “modifieraren”, “ledlista” and “föräldranod”), and no triple-identical Swedish prose letters. The live class reference has 13,131 translated strings and 11,564 empty strings; 373 false sinus-template translations remain to be corrected, so this component and the overall Godot project are still incomplete. The latest full verified download is `class-reference-sv-verified-2026-12-04.po`.


## Class-reference batch 042

`class-reference-batch-042.po` corrects 30 more strings that reused the unrelated sinus translation. All edits were checked against the source and local Godot Swedish terminology, then linted with `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (remaining hits are established project terms such as “peer”, “snäppläge” and “FileSystem-docka”), `msgfmt --check`, and a check for three identical consecutive letters in Swedish prose. The complete PO was uploaded through the Weblate API and verified by a new full download. Live class-reference status: 13,131 translated, 11,564 empty; 343 false sinus-template translations remain.


## Class-reference batch 043

`class-reference-batch-043.po` corrects 30 additional entries with the unrelated sinus translation, covering navigation, menu state, scene import and editor settings. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names/terms such as `NavigationServer` and “bitmasken”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded as a complete PO through the Weblate API; the new full download confirms all 30 changes. Live counts remain 13,131 translated and 11,564 empty, with 313 false sinus-template entries left.


## Class-reference batch 044

`class-reference-batch-044.po` corrects 30 additional entries with the sinus-template defect, including XR marker support, navigation metrics and physics parameters. Existing Swedish Godot terms were reused where applicable. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names such as `OpenXR` and `PhysicsBone3D`), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded as a complete PO using Weblate API; all 30 changes were verified in a new full download. Remaining in the live component: 13,131 translated, 11,564 empty and 283 false sinus-template entries.


## Class-reference batch 045

`class-reference-batch-045.po` corrects 30 more strings with the wrong sinus translation, covering rendering settings, viewports, scene-tree queries and editor timing. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical Godot compounds such as “3D-MSAA-läge” and “skin-bufferten”), `msgfmt --check`, and no triple-identical Swedish prose letters. Uploaded as a complete PO through Weblate API; a new full download confirms all 30 corrections. The live class reference has 13,131 translated strings, 11,564 empty strings, and 253 remaining sinus-template errors.


## Class-reference batch 046

`class-reference-batch-046.po` corrects 30 more unrelated sinus-template translations across text layout, glyph metrics and font settings. Swedish terminology for “glyph” follows the local Swedish translation memory (“glyf/glyfer”). Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (flags only validated technical terms such as “glyf” and “BiDi-algoritmen”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded as a complete PO and verified with a new full download. Live class-reference counts: 13,131 translated, 11,564 empty, 223 false sinus-template entries remain.


## Class-reference batch 047

`class-reference-batch-047.po` corrects 30 additional entries with the sinus-template translation, covering rendering enums, baked voxel data, connection states and body-joint tracking. Existing Godot terminology was checked against the local candidate and Swedish TM. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical compounds such as “kroppsleden” and “oktträdet”), `msgfmt --check`, and no triple-identical Swedish prose letters. Uploaded as a full PO and verified from a new download. Live class-reference counts: 13,131 translated, 11,564 empty; 193 false sinus-template entries remain.


## Class-reference batch 048

`class-reference-batch-048.po` corrects 30 more sinus-template errors in export settings, editor state and project metadata. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names/terms such as `DrawableTexture`, `PCK-kryptering`, “array” and “mipmappar”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and confirmed in a fresh full download. Current live counts: 13,131 translated, 11,564 empty, and 163 erroneous sinus-template strings still remain.


## Class-reference batch 049

`class-reference-batch-049.po` corrects 30 more false sinus-template translations across slot metadata, HTTP state, image data, bone-chain limits and editor controls. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names and terms such as `JNISingleton`, “ledbegränsning” and “ledlista”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and confirmed by a fresh full download. Live class-reference counts: 13,131 translated, 11,564 empty; 133 sinus-template errors remain.


## Class-reference batch 050

`class-reference-batch-050.po` corrects 30 additional false sinus-template entries in OpenXR swapchains, interaction profiles and spatial entities. OpenXR identifiers and markup were preserved. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical terminology including `OpenXR`, “swapchain” and “bindningsmodifierare”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded as a whole PO through Weblate API; a new full download verified the changes. Live class-reference counts: 13,131 translated, 11,564 empty; 103 sinus-template errors remain.


## Class-reference batch 051

`class-reference-batch-051.po` corrects 30 additional template errors in physics joints, soft bodies and popup menu sizing. The joint terminology was checked against Godot’s physics API descriptions and the local translations. Validation: `l10n-lint` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names/terms such as `Mesh`, “pin-led”, “mjukkropp” and “6DOF”), `msgfmt --check`, and no triple-identical Swedish prose letters. Uploaded as a whole PO through Weblate API and verified from a new full download. Live class-reference counts: 13,131 translated, 11,564 empty; 73 sinus-template errors remain.


## Class-reference batch 052

`class-reference-batch-052.po` fixes 30 more sinus-template strings, covering spring-bone settings, slider controls, loop modes and socket paths. The SpringBone center source was checked against Godot’s enum descriptions and translated as where the center is taken from. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only project terms and compounds such as “mittben”, “ledlista” and “socketen”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified from a fresh full download. Live counts: 13,131 translated, 11,564 empty; 43 sinus-template entries remain.


## Class-reference batch 053

`class-reference-batch-053.po` corrects 30 source/target mismatches from a repeated “inverted parameter value” template, including Animation, audio, modifiers, messages, file handling and stacked outlines. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical compounds), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified in a fresh full download. A further 85 strings still use that wrong template; other repeated bad templates also remain. Live class-reference counts: 13,131 translated and 11,564 empty.


## Class-reference batch 054

`class-reference-batch-054.po` corrects 30 additional entries incorrectly translated as “the inverse of the parameter,” across file sizes, options, graph nodes, stacked outlines/shadows and OpenXR extension hooks. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (only technical names/compounds such as `OpenXR`, “arrayen” and vector coordinate markup), `msgfmt --check`, and no triple-identical Swedish prose letters. Uploaded as a full PO through the Weblate API and verified from a fresh download. Fifty-five strings still have that wrong repeated translation; other bad templates remain.


## Class-reference batch 055

`class-reference-batch-055.po` corrects 31 additional false “inverted value” translations in spatial entities, menu items, RenderingServer flags and script backtraces. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (no unknown words beyond the established project term “mesh”), `msgfmt --check`, and no triple-identical Swedish prose letters. Uploaded as a whole PO through Weblate API and verified from a new full download. Twenty-four strings still use the bad inverse template; the selected-node template also remains under review.


## Class-reference batch 056

`class-reference-batch-056.po` corrects 24 existing translations affected by a repeated unrelated template (repeated inverse template in bone data, text editor gutters, grapheme positions and font hinting). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 057

`class-reference-batch-057.po` corrects 27 existing translations affected by a repeated unrelated template (repeated selected-nodes template in animation, rendering, editor and translation entries). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 058

`class-reference-batch-058.po` corrects 25 existing translations affected by a repeated unrelated template (repeated type-convert suggestion template in API migration hints). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 059

`class-reference-batch-059.po` corrects 11 existing translations affected by a repeated unrelated template (repeated accessor_type suggestion template and glTF accessor wording). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 060

`class-reference-batch-060.po` corrects 9 existing translations affected by a repeated unrelated template (repeated opposite-parameter template in physics and remapping entries). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 061

`class-reference-batch-061.po` corrects 8 existing translations affected by a repeated unrelated template (repeated clip-name template in editor, image, marker and body entries). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 062

`class-reference-batch-062.po` corrects 7 existing translations affected by a repeated unrelated template (repeated agent-radius template in export, rendering, XR and font entries). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.


## Class-reference batch 063

`class-reference-batch-063.po` corrects 18 existing translations affected by a repeated unrelated template (repeated sphere-radius, agent-speed, max-speed and transition-method templates). Each whole-file upload was verified with a fresh Weblate download. Quality checks: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review of reported words, source/target markup checks, and no three identical consecutive letters in Swedish prose.

The latest live full download has 13,131 translated strings and 11,564 empty strings in Class Reference. These batches repaired already-filled but incorrect strings, so they did not change coverage. The large sinus-template and inverse-template errors are cleared; further review of repeated strings and translation gaps continues.


## Class-reference batch 064

`class-reference-batch-064.po` adds 20 locally reviewed translations in the AnimationNode reference, including blend-track interpolation, blend precedence, input blending, tree signals and resource descriptions. Markup, code references and newlines were checked. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review (reported hits are established Godot terms such as `AnimationNode`, “animeringsnod” and “blend shape”), `msgfmt --check`, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO; the latest full download confirms 13,151 translated strings and 11,544 empty strings.

## Class-reference batch 065

`class-reference-batch-065.po` adds 20 locally reviewed translations in the Animation reference, covering update modes, custom timelines, blend spaces, synchronization and inactive animations. Source markup and newline counts were preserved; the example code block was copied unchanged. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; suggestions reviewed against Godot terminology), msgfmt structure, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download: 13,169 translated strings and 11,524 empty strings. The translated-count increase was 18 because two translations matched existing text.

## Class-reference batch 066

`class-reference-batch-066.po` adds 10 reviewed strings for animation loop behavior, remaining time, animation observers and signals. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv review, and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 067

`class-reference-batch-067.po` adds 12 reviewed strings for animation state-machine transitions, synchronized animation nodes and time control. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API-tag fragments and established Godot terminology), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 068

`class-reference-batch-068.po` adds 10 reviewed strings for animation transitions, playback and callback modes. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API strings and reviewed technical compounds), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 069

`class-reference-batch-069.po` adds 6 reviewed strings for animation status and playback controls. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are code literals), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 070

`class-reference-batch-070.po` adds 8 reviewed strings for animation seeking and Area2D override modes. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API names and code literals), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 071

`class-reference-batch-071.po` adds 9 reviewed strings for area lights and Array methods. Markup, code literals and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API terms and the established Array terminology), and no three identical consecutive letters in Swedish prose (code literals excluded). Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 072

`class-reference-batch-072.po` adds 6 reviewed Array method descriptions for read-only mode, min/max and element removal. Markup and newline counts are preserved. Validation on the delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API vocabulary), and no three identical consecutive letters in Swedish prose (code literals excluded). Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 073

`class-reference-batch-073.po` adds 4 reviewed Array descriptions for resizing, indexed assignment, size and equality. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 errors; 2 reviewed warnings about current/actual wording and adjacent code tags), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code vocabulary), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 074

`class-reference-batch-074.po` adds 8 reviewed AnimationNode descriptions for additive, linear and subtractive blending, blend weights, and time synchronization. The code example and all markup/newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code terminology), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 075

`class-reference-batch-075.po` adds 5 reviewed strings for animation playback and Area2D. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code terminology), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 076

`class-reference-batch-076.po` adds 5 reviewed Array descriptions for reverse search, randomization and lexicographic comparison. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code terms), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 077

`class-reference-batch-077.po` adds 4 reviewed descriptions for Array element removal/access and mesh surfaces/blend shapes. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are reviewed Godot compounds), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 078

`class-reference-batch-078.po` adds 3 reviewed descriptions for gravity distance, area lights and Array access. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 errors; 1 reviewed warning caused by adjacent code tags), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are renderer/API names and technical terms), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 079

`class-reference-batch-079.po` adds 2 reviewed Array method descriptions for mapping and slicing. Both embedded examples are preserved verbatim; markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are example code), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 080

`class-reference-batch-080.po` adds 2 reviewed Array descriptions for sorting and concatenation. Embedded examples are preserved verbatim; markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 errors; 1 reviewed URL-preservation warning despite the Wikipedia URL being unchanged verbatim), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are unchanged code examples), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 081

`class-reference-batch-081.po` adds 3 reviewed Array comparison descriptions and the occlusion culling term, using existing Godot terminology. Markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code vocabulary), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Class-reference batch 082

`class-reference-batch-082.po` reuses 10 translations from the local candidate that were still blank on Weblate, after line review. Added markup in two candidate strings was removed to match the source, and the animation player wording was adjusted. All code blocks are identical to source; markup and newline counts are preserved. Validation: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining hits are API/code terminology and established Godot words), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Documentation batch 011

`documentation-batch-011.po` applies 260 locally reviewed translations from the saved candidate to strings still empty in Weblate. Seven descriptions were repaired after lint exposed missing numeric details, omitted explanations and one outdated setting path; eight editor setting paths use the existing localized property labels. The uploaded file was rebased onto a fresh full Weblate download to preserve newer live translations. All code blocks, markup and newlines were checked. Validation: `l10n-lint --terminology` (0 errors, 0 warnings; two informational signals reviewed: a method identifier boundary and an unchanged OpenXR type name), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; unknown tokens are API/markup/code/English names in the documentation), `msgfmt --check` (only default metadata warnings), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download.

## Godot terminology list and Class Reference corrections

Added `TERMINOLOGY.md`, combining exact FOSS term-bank and Swedish-TM evidence with Godot-specific decisions, then used it to correct three existing Class Reference targets: two `Call Method` references now match the editor label “Anropa metod”, and generic `Mesh` prose uses the FOSS term-bank `nät`. Validation on the correction delta: `l10n-lint --terminology` (0 issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; no unknown terms), and no three identical consecutive letters in Swedish prose. Uploaded through the Weblate API as a whole PO and verified with a fresh full download; coverage remains 13,276 translated and 11,417 empty.

## Documentation batch 012

`documentation-batch-012.po` adds three reviewed RichTextLabel effect headings: Wave → “Våg”, Pulse → “Puls”, and Fade → “Toning”. WebXR `grip` is an API field in a code-style table and remains unchanged; SMAA remains an acronym. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; no unknown terms), and no three identical consecutive letters in Swedish prose. Uploaded the complete PO after a fresh Weblate download and verified it with a second full download: 20,367/29,722 translated, 9,355 empty.

## Documentation batch 013

`documentation-batch-013.po` adds 26 line-reviewed strings covering Godot 4.7 migration notes, directional-light contact shadows, Trail3D, and particle trails. Godot editor setting labels, identifiers, links, code, markup, and capitalization were checked against context and existing catalog terminology. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed proper names, identifiers and technical compounds), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO after a fresh download and verified all 26 targets with a second full download: 20,393/29,722 translated, 9,329 empty.

## Documentation batch 014

`documentation-batch-014.po` adds 5 strings about decal limits, antialiasing properties and animation-tree blend points. Editor labels were checked against the localized editor catalog; API identifiers and links were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed renderer/property terminology), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO and verified all 5 targets after a fresh full download: 20,398/29,722 translated, 9,324 empty.

## Documentation batch 015

`documentation-batch-015.po` adds 22 reviewed strings for offline movie rendering, its use cases, performance properties, Movie Maker mode, and its activation/status. Figure captions keep the source punctuation boundary; links, product names, inline code and emphasis are preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed product/API names and Godot terms), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO and verified all 22 targets in a second full download: 20,420/29,722 translated, 9,302 empty.

## Documentation batch 016

`documentation-batch-016.po` adds 4 strings about Movie Maker output paths and scene metadata. The `movie_file` key, String type, root-node meaning, keyboard shortcuts and markup are preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; only Movie Maker and macOS names flagged), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO and verified all 4 targets through a second full download: 20,424/29,722 translated, 9,298 empty.

## Documentation batch 017

`documentation-batch-017.po` adds 8 strings on high-resolution movie rendering, supersampling, stretch modes, and viewport/window sizing. Project-setting labels were matched against the localized Godot Properties catalog, and the documentation cross-reference and code values were preserved. Validation: `l10n-lint --terminology` (no errors or warnings after restoring the cross-reference), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; only a reviewed Godot term/property inflection and names flagged), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO and verified all 8 targets through a second full download: 20,432/29,722 translated, 9,290 empty.

## Documentation batch 018

`documentation-batch-018.po` adds 22 strings on FFmpeg post-processing, file conversion, trimming, resizing and motion blur. Command flags, codec names, sample paths, numerals and cross-references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are codec/API names and technical compounds), no three identical consecutive letters, and markup delimiters preserved. Uploaded the complete PO and verified all 22 targets in a second full download: 20,454/29,722 translated, 9,268 empty.

## Documentation batch 019

`documentation-batch-019.po` adds 10 strings for a shader-based color-key effect and its UI controls. The source has a malformed signal-handling sentence; the translation repairs its intended instruction and retains both `Control` code references. The shader filename is corrected to `ChromaKeyShader.gdshader`; this creates one reviewed `l10n-lint` end-stop warning because the English source places sentence punctuation inside the quoted filename. Other validation: `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; flags are reviewed Godot/shader terminology), no three identical consecutive letters, and all code/markup delimiters preserved. The fresh full PO was downloaded before merging and uploaded; a second whole-file download verified all 10 targets: 20,464/29,722 translated, 9,258 empty.

## Documentation batch 020

`documentation-batch-020.po` adds 12 strings for image import types, cubemap templates, 3D detection and the Output panel. The UI label `Detektera 3D`, resource identifiers, coordinates, download targets and markup were checked against Godot resources and terminology. Validation: `l10n-lint --terminology` (no errors or warnings; three informational numeric signals are spelled-out dimension words), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed Godot/graphics terms), no three identical consecutive letters, and markup delimiters preserved. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 12 targets: 20,476/29,722 translated, 9,246 empty.

## Documentation batch 021

`documentation-batch-021.po` adds 6 strings on texture filtering/repeat modes and lossless, lossy, VRAM and Basis Universal compression. Mode names follow the existing Godot catalog and Swedish TM; shader identifiers and technical properties remain intact. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed Godot/API terms), no three identical consecutive letters, and markup delimiters preserved. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 6 targets: 20,482/29,722 translated, 9,240 empty.

## Documentation batch 022

`documentation-batch-022.po` adds 27 strings for the image-compression comparison and memory-use tables. Mode names, status markers, table values, units and pixel dimensions were checked and preserved where fixed; missing numeric-only targets were set to the same value as their source. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are codec names, units and Godot graphics terms), no three identical consecutive letters, and table markup preserved. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified the targets: 20,509/29,722 translated, 9,213 empty.

## Documentation batch 023

`documentation-batch-023.po` adds 7 strings on texture quality after 3D detection, mipmaps, memory savings and the Inspector preview. Godot editor panel names match the localized catalog; percentages, codecs, cross-references and credit link were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; only a proper name and graphics terms flagged), no three identical consecutive letters, and markup preserved. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified the targets: 20,516/29,722 translated, 9,206 empty.

## Class Reference batch 083

`class-reference-batch-083.po` adds 5 strings for AnimationNodeExtension, TimeSeek, AnimationNodeTransition, Area2D and AreaLight3D. Embedded GDScript/C# examples are byte-for-byte unchanged; class references, code tags, numbers and markup were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; only a renderer name, class-name compound and reviewed graphics terms flagged), no three identical consecutive letters, and all embedded code blocks match the source. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 5 targets. Weblate now reports 13,281/24,695 translated, 11,412 empty and 68 failing checks (two fuzzy entries are included in the 13,283 non-empty PO strings).

## Class Reference batch 084

`class-reference-batch-084.po` adds 7 Array overview/constructor/method entries for typed arrays, `all`, `any`, `append_array`, `bsearch` and `pick_random`. All embedded GDScript/C# examples are byte-for-byte unchanged; API references, code tags, numbers and links were checked. Validation: `l10n-lint --terminology` (no errors; three reviewed warnings are markup-related: the duplicate-word checker counts repeated `[code]` tags, and the URL checker reports the two unchanged Wikipedia links), `svlang skrivregler` (no findings), Hunspell-sv (`sv_SE`; remaining flags are reviewed Array terminology), no three identical consecutive letters, and all code blocks match the source. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified the 7 targets. Weblate now reports 13,288/24,695 translated, 11,405 empty and 68 failing checks (two fuzzy entries are included in the 13,290 non-empty PO strings).

## Class Reference batch 085

`class-reference-batch-085.po` adds 3 Array method entries for `bsearch_custom`, `reduce` and `sort_custom`. Embedded GDScript examples are byte-for-byte unchanged; API references, code tags, numbers and links were checked. Validation: `l10n-lint --terminology` (no errors; two reviewed URL-preservation warnings stem from BBCode links that are present unchanged), `svlang skrivregler` (no findings), Hunspell-sv (remaining flags are reviewed API/technical words), no three identical consecutive letters, and all code blocks match the source. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified the 3 targets. The PO now has 13,293 non-empty strings including two fuzzy entries, with 11,402 empty strings; Weblate count will be refreshed in the next status check.

## Class Reference batch 086

`class-reference-batch-086.po` adds 8 PackedByteArray entries for byte storage, array construction, byte-order swapping and floating-point decoding. The embedded GDScript example is byte-for-byte unchanged; values, parameters and markup were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (remaining flags are reviewed API terminology and technical compounds), no three identical consecutive letters, and code blocks match the source. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 8 targets. Weblate now reports 13,299 translated, 11,394 empty and 68 failing checks (two fuzzy entries are included in the 13,301 non-empty PO strings).

## Class Reference batch 087

`class-reference-batch-087.po` adds 17 descriptions for rendering drivers, standard directories and standard I/O devices. Command examples, path names, parameters and markup were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/platform and technical terms), no three identical consecutive letters, and code markup retained. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 17 targets. Weblate now reports 13,316 translated, 11,377 empty and 68 failing checks (two fuzzy entries are included in the 13,318 non-empty PO strings).

## Class Reference batch 088

`class-reference-batch-088.po` adds 6 OS methods covering process termination, moving files to the recycle bin, custom loggers, permission requests and sandbox folder access. Code examples, permission identifiers and API references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed permission identifiers and platform names flagged), no three identical consecutive letters, and all embedded code/tag blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 6 targets. Weblate now reports 13,322 translated, 11,371 empty and 68 failing checks (two fuzzy entries are included in the 13,324 non-empty PO strings).

## Class Reference batch 089

`class-reference-batch-089.po` adds 4 OS entries for MIDI initialization, opening files, and reading raw or UTF-8 input from standard input. Commands, pipe characters, API references, platform names and markup were preserved. Validation: `l10n-lint --terminology` (no errors; one reviewed warning is an unchanged Can I Use URL in BBCode), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/platform and technical terms), no three identical consecutive letters, and all code contents/markup delimiters match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 4 targets. Weblate now reports 13,326 translated, 11,367 empty and 68 failing checks (two fuzzy entries are included in the 13,328 non-empty PO strings).

## Class Reference batch 090

`class-reference-batch-090.po` adds 6 descriptions for thread naming, safe file writing, environment variables, frame delta smoothing and low-processor modes. API references and markup were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed project/platform terms flagged), no three identical consecutive letters, and all code content matches the source. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 6 targets. Weblate now reports 13,332 translated, 11,361 empty and 68 failing checks (two fuzzy entries are included in the 13,334 non-empty PO strings).

## Class Reference batch 091

`class-reference-batch-091.po` adds 3 OS descriptions for automatic restart, opening resources and opening file locations. Command examples, URI values, API references and markup were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed code/API/platform terms flagged), no three identical consecutive letters, and code contents and link counts match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 3 targets. Weblate now reports 13,335 translated, 11,358 empty and 68 failing checks (two fuzzy entries are included in the 13,337 non-empty PO strings).

## Class Reference batch 092

`class-reference-batch-092.po` adds 8 OperatingSystem entries for global cache/config/data directories, MIDI devices, distribution name, secure random bytes, environment variables and executable paths. API references and markup were preserved. Validation: `l10n-lint --terminology` (no errors; one reviewed warning is an unchanged Can I Use URL in BBCode), `svlang skrivregler` (no findings), Hunspell-sv (remaining flags are reviewed product/platform terms and technical compounds), no three identical consecutive letters, and code values/URL counts match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 8 targets. Weblate now reports 13,343 translated, 11,350 empty and 68 failing checks (two fuzzy entries are included in the 13,345 non-empty PO strings).

## Class Reference batch 093

`class-reference-batch-093.po` adds 13 OperatingSystem entries for granted permissions, device/platform names, process exit status, application IDs, processor details, memory use, standard stream devices, certificates and common directories. Embedded platform examples and code values were preserved; the original OS-name code examples remain byte-for-byte unchanged. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, platform and hardware identifiers), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 13 targets. Weblate now reports 13,356 translated, 11,337 empty and 68 failing checks (two fuzzy entries are included in the 13,358 non-empty PO strings).

## Class Reference batch 094

`class-reference-batch-094.po` adds 3 descriptions for host/preferred locales and memory information. Locale structure tokens, API references, values and markup were preserved. Validation: `l10n-lint --terminology` (no errors; URL warnings are unchanged Wikipedia BBCode links; one false-friend warning was reviewed and the target correctly says “faktiska mängden”), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/locale/memory terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 3 targets. Weblate now reports 13,359 translated, 11,334 empty and 68 failing checks (two fuzzy entries are included in the 13,361 non-empty PO strings).

## Class Reference batch 095

`class-reference-batch-095.po` adds 2 command-line argument descriptions. Embedded GDScript and C# examples are byte-for-byte unchanged; options and API references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed command-line terms flagged), no three identical consecutive letters, and all code blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified both targets. Weblate now reports 13,361 translated, 11,332 empty and 68 failing checks (two fuzzy entries are included in the 13,363 non-empty PO strings).

## Class Reference batch 096

`class-reference-batch-096.po` adds 8 descriptions for system fonts, temporary directories, device identity, export templates, child-process state, sandboxing and persistent user storage. API names, font aliases and code values were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, platform and font-alias terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 8 targets. Weblate now reports 13,369 translated, 11,324 empty and 68 failing checks (two fuzzy entries are included in the 13,371 non-empty PO strings).

## Class Reference batch 097

`class-reference-batch-097.po` adds 5 entries for substitute fonts, per-project user-data paths, OS production/marketing versions and graphics driver details. The embedded driver-info example is byte-for-byte unchanged; paths, placeholders and API references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, platform, driver and product terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 5 targets. Weblate now reports 13,374 translated, 11,319 empty and 68 failing checks (two fuzzy entries are included in the 13,376 non-empty PO strings).

## Class Reference batch 098

`class-reference-batch-098.po` adds 2 entries for platform feature tags and Unicode keycodes. Host-platform tags and embedded GDScript/C# examples are byte-for-byte unchanged. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed feature-tag/API identifiers flagged), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified both targets. Weblate now reports 13,376 translated, 11,317 empty and 68 failing checks (two fuzzy entries are included in the 13,378 non-empty PO strings).

## Class Reference batch 099

`class-reference-batch-099.po` adds 14 PackedByteArray descriptions for decompression, encoding numbers and variants, removal/index access, and conversion to ASCII/Latin-1, system multibyte and UTF strings. API references, code values, limits and links were preserved. Validation: `l10n-lint --terminology` (no errors; one reviewed URL warning comes from a BBCode link that remains unchanged), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, codec and technical terms), no three identical consecutive letters, and all inline code values match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 14 targets. Weblate now reports 13,390 translated, 11,303 empty and 68 failing checks (two fuzzy entries are included in the 13,392 non-empty PO strings).

## Class Reference batch 100

`class-reference-batch-100.po` adds 9 PackedByteArray entries for Variant decoding, hexadecimal output, resizing/removal and conversions to color, float and vector arrays. Code examples and numeric expressions were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API terms and compounds), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 9 targets. Weblate now reports 13,399 translated, 11,294 empty and 68 failing checks (two fuzzy entries are included in the 13,401 non-empty PO strings).

## Class Reference batch 101

`class-reference-batch-101.po` adds 10 PackedColorArray and PackedDataContainer entries. Embedded GDScript/C# and text-output blocks are byte-for-byte unchanged; inline code, types and API references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API terms and code/output words), no three identical consecutive letters, and all code blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 10 targets. Weblate now reports 13,409 translated, 11,284 empty and 68 failing checks (two fuzzy entries are included in the 13,411 non-empty PO strings).

## Class Reference batch 102

`class-reference-batch-102.po` adds 10 PackedFloat32Array entries for array behavior, search/count/removal, indexed access, sorting and conversion to bytes. API references and numeric values were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/numeric terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 10 targets. Weblate now reports 13,419 translated, 11,274 empty and 68 failing checks (two fuzzy entries are included in the 13,421 non-empty PO strings).

## Class Reference batch 103

`class-reference-batch-103.po` adds 9 PackedFloat64Array, PackedInt32Array and PackedInt64Array descriptions for numeric ranges, indexed access and byte conversion. Numeric bounds, code values, API references and type names were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed technical compounds/API terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 9 targets. Weblate now reports 13,428 translated, 11,265 empty and 68 failing checks (two fuzzy entries are included in the 13,430 non-empty PO strings).

## Class Reference batch 104

`class-reference-batch-104.po` adds 6 PackedScene and PackedStringArray entries for scene saving/loading, string arrays, indexed access and UTF-8 conversion. Both PackedScene examples and the PackedStringArray example are byte-for-byte unchanged; API references and code values were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, code identifiers and compounds), no three identical consecutive letters, and all code blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 6 targets. Weblate now reports 13,434 translated, 11,259 empty and 69 failing checks (two fuzzy entries are included in the 13,436 non-empty PO strings).


## Class Reference fix 001

Corrected the PackedScene overview example to keep the source numeral `3` unchanged (the prior wording spelled it out). The unchanged embedded GDScript/C# examples remain byte-for-byte identical. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (only reviewed code identifiers flagged), no three identical consecutive letters, and all code blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified the correction. Weblate still reports 13,434 translated, 11,259 empty and 69 failing checks; its public REST unit resource exposes only a boolean failure flag, so the specific check name cannot be retrieved with the current API.

## Class Reference batch 105

`class-reference-batch-105.po` adds 11 PackedVector2Array entries for array behavior, constructors, search/count/removal, indexing, sorting and inverse transforms. API references and code values were preserved; the constructor code remains unchanged. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API, method-name and technical terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 11 targets. Weblate now reports 13,445 translated, 11,248 empty and 69 failing checks (two fuzzy entries are included in the 13,447 non-empty PO strings).

## Class Reference batch 106

`class-reference-batch-106.po` adds 4 PackedVector3Array descriptions for array behavior, construction, indexed access and inverse transforms. The constructor example and inline code remain unchanged; API references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/type terms), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 4 targets. Weblate now reports 13,449 translated, 11,244 empty and 69 failing checks (two fuzzy entries are included in the 13,451 non-empty PO strings).

## Class Reference batch 107

`class-reference-batch-107.po` adds 14 PackedVector4Array and PacketPeer entries for construction, indexing, slicing, comparisons and packet protocols. Constructor code and inline values were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed API/type identifiers and compounds), no three identical consecutive letters, and all code contents match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 14 targets. Weblate now reports 13,463 translated, 11,230 empty and 69 failing checks (two fuzzy entries are included in the 13,465 non-empty PO strings).

## Class Reference batch 108

`class-reference-batch-108.po` adds 6 PacketPeer and PacketPeerUDP descriptions for buffer sizing, DTLS, stream wrapping, UDP examples/binding and waiting for packets. Both packet examples are byte-for-byte unchanged; protocol names, addresses and API identifiers were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed protocol/API names and address tokens), no three identical consecutive letters, and all code blocks match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 6 targets. Weblate now reports 13,469 translated, 11,224 empty and 69 failing checks (two fuzzy entries are included in the 13,471 non-empty PO strings).

## Class Reference batch 109

`class-reference-batch-109.po` adds 14 Panel, PanoramaSkyMaterial and Parallax2D descriptions and labels. Code values, API references and the external tool link were preserved. Validation: `l10n-lint --terminology` (no errors; one reviewed URL warning is caused by the unchanged URL inside BBCode), `svlang skrivregler` (no findings), Hunspell-sv (reviewed Godot/API and graphics terms), no three identical consecutive letters, and code values/markup match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 14 targets. Weblate now reports 13,483 translated, 11,210 empty and 69 failing checks (two fuzzy entries are included in the 13,485 non-empty PO strings).

## Class Reference batch 110

`class-reference-batch-110.po` adds 9 Parallax2D and ParallaxLayer descriptions for scrolling limits, offsets, scaling and repeat intervals. Inline code values and Godot references were preserved. Validation: `l10n-lint --terminology` (no issues), `svlang skrivregler` (no findings), Hunspell-sv (reviewed code/API names), no three identical consecutive letters, and all inline code values match. A fresh complete PO was downloaded before merging and uploaded; a second whole-file download verified all 9 targets. Weblate now reports 13,492 translated, 11,201 empty and 69 failing checks (two fuzzy entries are included in the 13,494 non-empty PO strings).


## Class-reference batch 111

Uploaded 20 reviewed empty `ParticleProcessMaterial` entries using a fresh full PO download and full-file upload to Hosted Weblate. A second full PO download confirmed each target. The live class reference now reports 13,512/24,695 translated, 2 fuzzy entries, and 71 failing checks.

Validation: `msgfmt --check` passes (only two pre-existing default header warnings); `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. A Hunspell-sv pass was run with Godot markup and code identifiers filtered; remaining unknowns are class/type identifiers and reviewed technical compounds (`partikelattraktorer`, `partikelssystemets`, `hörnfärger`) recorded in the Godot term list. No dictionary source changes were made.

## Class-reference batch 112

Uploaded and re-downloaded the full PO after adding 12 short AStar2D/AStar3D and Container descriptions. Verified all 12 target strings against a fresh full-file download. Live class-reference status: 13,524/24,695 translated, 2 fuzzy entries, 71 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings.

## Class-reference batch 113

Uploaded and re-downloaded the full PO with 11 translations for ArrayMesh, rendering buffers, occluders, AspectRatioContainer, and AStar2D path results. Verified the full code snippets and URL destinations are preserved and each target matches after download. Live class-reference status: 13,535/24,695 translated, 2 fuzzy entries, 71 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and one known BBCode URL parser warning (the destination is unchanged, verified directly); `svlang skrivregler` reports no findings. Hunspell-sv was run with Godot markup and code removed; unknown signals are technical vocabulary and identifiers reviewed in context.

## Class-reference batch 114

Uploaded 38 reviewed particle-process material descriptions and related flags, then re-downloaded the complete PO and verified every target. Live status: 13,573/24,695 translated, 2 fuzzy entries, 71 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv was run with markup and code removed. No Swedish triple-letter sequences were found; remaining unknowns are technical terms/API identifiers reviewed in context.

## Class-reference batch 115

Uploaded 18 reviewed AStarGrid2D descriptions and verified each string in a fresh whole-file PO download. Live status is 13,591/24,695 translated, 2 fuzzy entries, and 72 failing checks (up from 71; exact Weblate check labels are not available through the REST unit endpoint).

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv was run after removing markup and code; remaining signals are the AStarGrid2D identifier and the established Godot term `array`. No Swedish prose has three identical letters in a row.

## Class-reference batch 116

Uploaded 9 empty audio-effect descriptions and verified them in the freshly downloaded complete PO. Other candidate strings had been filled in Weblate during work and were left intact. Live status is 13,600/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings.

## Class-reference batch 117

Uploaded 9 empty AtlasTexture and audio-effect descriptions and verified each string from a fresh full PO download. Live status is 13,609/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a boundary-markup informational note; `svlang skrivregler` reports no findings. Hunspell-sv was run with markup and code removed; remaining signals are code identifiers and audio/engine terms. No Swedish prose contains a triple-letter sequence.

## Class-reference batch 118

Uploaded six lengthy AStar2D/AStar3D descriptions with code samples. Fresh full-file download verified each target. All `[codeblocks]`, GDScript and C# snippets remain byte-for-byte identical. Live status is 13,615/24,695 translated, 2 fuzzy entries, 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv signals are only Godot/API identifiers and `array`. Swedish prose contains no triple-letter sequences.

## Class-reference batch 119

Uploaded 20 translations for the AStarGrid2D update behavior and chorus effect controls, then downloaded and verified the complete PO. Live status is 13,635/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv was run after markup removal; remaining technical signals were numeric/code tokens and the established effect label `chorus-effekt`. No Swedish prose contains a triple-letter sequence.

## Class-reference batch 120

Uploaded eight compressor descriptions and verified each target in a fresh whole-file PO. Live status is 13,643/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv was run after markup removal, with no Swedish prose flags. No triple-letter runs occur in these translations.

## Class-reference batch 121

Uploaded 12 delay-effect control descriptions and verified each in the freshly downloaded full PO. Live status is 13,655/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no issues; `svlang skrivregler` reports no findings. Hunspell-sv was run with markup removed; remaining signals are numeric/code values only. No triple-letter runs occur in these translations.

## Class-reference batch 122

Uploaded ten distortion/equalizer/filter descriptions and verified each target in a fresh full PO. Live status is 13,665/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` report no issues. Hunspell-sv was run with markup removed; remaining signals are numeric values and EQ. No triple-letter runs occur in these translations.

## Class-reference batch 123

Uploaded eight distortion/equalizer/filter descriptions and verified each target in a fresh full PO. Live status is 13,673/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` report no issues. Hunspell-sv was run with markup removed; remaining signals are API-class labels and specialist terms (`arctangenskurva`, `notchfilter`, `sigmoidfunktion`) reviewed in context. No triple-letter runs occur in these translations.

## Class-reference batch 124

Uploaded eight delay/filter descriptions and verified each target in a fresh full PO. Live status is 13,681/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added reviewed audio filter terms (`bandpassfilter`, `notchfilter`) and equalizer/distortion terms to the project terminology list.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` report no issues. Hunspell-sv was run with markup removed; the one remaining signal, `notchfilter`, is supported by reviewed Tenacity FOSS terminology. No triple-letter runs occur in these translations.

## Class-reference batch 125

Uploaded 12 limiter and high-shelf descriptions, then verified every target in a fresh full PO. Live status is 13,693/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` report no issues. Hunspell-sv was run with markup removed; remaining signals are numeric units/values and acronym ISP. No triple-letter runs occur in these translations.

## Class-reference batch 126

Uploaded 15 high-pass, audio-effect-instance, low-pass/shelf, notch, and panner descriptions. All targets were verified in a fresh complete PO. Live status is 13,708/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` report no issues. Hunspell-sv signals are code identifiers, boolean/code values, and reviewed FOSS terminology `notchfilter`. No triple-letter runs occur in these translations.

## Class-reference batch 127

Uploaded 11 Phaser and pitch-shift descriptions and verified each target in a fresh whole-file PO. Live status is 13,719/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `phaser` and `allpassfilter` to the Godot glossary as contextual audio terms.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a known BBCode URL parser warning. The Fast Fourier transform URL target was checked directly and remains identical. `svlang skrivregler` reports no findings. Hunspell-sv was run with markup removed; remaining signals are reviewed project audio terms. No triple-letter runs occur in these translations.

## Class-reference batch 128

Uploaded nine reverb/reverberation descriptions and verified each target in a fresh whole-file PO. Live status is 13,728/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup removed) report no issues. No triple-letter runs occur in these translations.

## Class-reference batch 129

Uploaded nine spectrum-analyzer descriptions and verified each string in a fresh complete PO. Live status is 13,737/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup removed) report no issues. No triple-letter runs occur in these translations.


## Class-reference batch 130

Uploaded eight audio recording, stereo manipulation, and Doppler listener descriptions, then verified every target in a fresh whole-file PO. Live status is 13,747/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: full-catalog `msgfmt --check` passes with the same two default header warnings; `svlang skrivregler` and Hunspell-sv (markup removed) report no issues. `l10n-lint` reports no errors and one known URL parser warning on the Doppler-effect BBCode link; the URL target remains unchanged. The separate Hunspell dictionary scan found 33 entries with triple repeated letters, including acronyms and likely misspellings; dictionary cleanup remains a separate review item.


## Class-reference batch 131

Uploaded ten Doppler-listener, audio-sample, bus, driver, and microphone-buffer descriptions. Verified all targets in a fresh complete PO. Live status is 13,757/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and Hunspell-sv (markup removed) report no issues; remaining Hunspell signals are code identifiers/values. `l10n-lint` reports no errors and two known BBCode URL parser warnings on the Doppler-effect links; both destinations are preserved exactly.


## Class-reference batch 132

Uploaded 12 audio-stream registration, playback, bus, microphone, and stream descriptions. Verified every target in a fresh complete PO. Live status is 13,769/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added reviewed terms for `ljudström`, `ljudsampling`, `ljuddrivrutin`, and `Dopplereffekt`.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass; Hunspell-sv (markup removed) only signals code identifiers, booleans, format names and flags. No repeated-letter runs occur in these translations.


## Class-reference batch 133

Uploaded 12 audio-stream beat, tempo, metadata, loop and playback method descriptions, and verified them in a fresh complete PO. Live status is 13,781/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv was checked with markup and code identifiers removed; signals remaining were API field names, format tags, booleans and BPM. No triple-letter runs occur in these translations.


## Class-reference batch 134

Uploaded 11 audio-stream duration, playback, channel, and sample-rate descriptions. Verified every target in a fresh complete PO. Live status is 13,792/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a known URL parser warning for the Nyquist–Shannon link; the link destination is unchanged. The two boundary-character notices are for entries beginning with `[AudioServer]`. `svlang skrivregler` and Hunspell-sv (markup and identifiers removed) pass.


## Class-reference batch 135

Translated the prose surrounding the GDScript and C# sine-wave generator example, preserving code verbatim. Uploaded and verified the new target in a fresh complete PO. Live status is 13,793/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass; Hunspell-sv (markup and code example removed) reports only class and language names.


## Class-reference batch 136

Uploaded 12 interactive music stream descriptions and verified them in a fresh whole-file PO. Live status is 13,805/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `ljudklipp`, `utfyllnadsklipp`, `övergångstabell`, and `buffertunderflöde` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup/API identifiers removed) pass. No repeated-letter runs occur in these translations.


## Class-reference batch 137

Uploaded 12 interactive music clip and transition settings and verified them in a fresh complete PO. Live status is 13,817/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup/API identifiers removed) pass. No repeated-letter runs occur in these translations.


## Class-reference batch 138

Uploaded 12 transition modes and an MP3 audio-stream resource description; verified all targets in a fresh whole-file PO. Live status is 13,829/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) reports only format, build-option and code names.


## Class-reference batch 139

Uploaded 12 MP3 and Ogg Vorbis resource descriptions, including a code example whose code block was verified unchanged. Confirmed each target in a fresh whole-file PO. Live status is 13,841/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv was run with markup, code, and format names removed; remaining signals are Ogg Vorbis tag and codec names.


## Class-reference batch 140

Uploaded 12 audio-stream playback parameter and mixing descriptions, then verified every target in a fresh complete PO. Live status is 13,853/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup/API identifiers removed) pass.


## Class-reference batch 141

Uploaded 12 interactive, Ogg Vorbis, and playlist playback descriptions; verified all targets in a fresh whole-file PO. Live status is 13,865/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup/API identifiers removed) pass.


## Class-reference batch 142

Uploaded 12 polyphonic playback, resampling, and AudioStreamPlayer descriptions; verified them in a fresh whole-file PO. Live status is 13,877/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology`, `svlang skrivregler`, and Hunspell-sv (markup/API identifiers removed) pass.


## Class-reference batch 143

Uploaded 12 AudioStreamPlayer state and configuration descriptions; verified them in a fresh whole-file PO. Live status is 13,889/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) reports only boolean values.


## Class-reference batch 144

Uploaded 12 volume, Doppler, and stereo-panning descriptions; verified all targets in a fresh whole-file PO. Live status is 13,901/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `panorering`, `Doppler-spårning`, and `azimutvinkel` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a known BBCode URL parser warning for the StereoPannerNode documentation link, whose destination is preserved exactly. `svlang skrivregler` passes; Hunspell-sv signals are technical names and terms.


## Class-reference batch 145

Uploaded 12 playlist and random-pitch descriptions, then verified every target in a fresh complete PO. Live status is 13,913/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) reports only code identifiers and codec labels.


## Class-reference batch 146

Uploaded 12 randomized and synchronized audio-stream descriptions; verified all targets in a fresh complete PO. Live status is 13,925/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `slumpmässig tonhöjdsvariation`, `sannolikhetsvikt`, and `i synk` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv was run with markup/API code removed; signals remaining were code property names and numeric formula fragments.


## Class-reference batch 147

Uploaded 12 WAV loading, saving, codec, and metadata descriptions; verified all targets in a fresh whole-file PO. Live status is 13,937/24,695 translated, 2 fuzzy entries, and 72 failing checks. The code example in the file-loading description was preserved and checked unchanged.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup and code removed) reports only codec and format names.


## Class-reference batch 148

Uploaded 12 QOA, await-tween, screen-buffer and button descriptions; verified all targets in a fresh complete PO. Live status is 13,949/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `bakbuffert`, `textur för skärmläsning`, and `shader för att läsa av skärmen` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API names removed) reports only a codec name, proper names and code terms.


## Class-reference batch 149

Uploaded 12 button and material descriptions; verified every target in a fresh whole-file PO. Live status is 13,961/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API names removed) reports only the established technical term `shaders`.


## Class-reference batch 150

Uploaded 12 BaseMaterial3D property descriptions and verified all targets in a fresh whole-file PO. Live status is 13,973/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added reviewed terms for anisotropy, bent normal maps, alpha antialiasing, and vertex data.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and two known BBCode URL parser warnings; both URL destinations are identical to the sources. `svlang skrivregler` passes. Hunspell-sv signals are technical vocabulary and identifiers.


## Class-reference batch 151

Uploaded 12 BaseMaterial3D rendering properties; verified every target in a fresh complete PO. Live status is 13,985/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `hörnförstoring`, `ytviktade normaler`, and `frustumlåge` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a known BBCode parser warning on the face-weighted-normals URL; the URL destination is preserved exactly. `svlang skrivregler` passes.


## Class-reference batch 152

Uploaded 12 particle animation, refraction, shading, specular, and stencil descriptions; verified all targets in a fresh whole-file PO. Live status is 13,997/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) signals particle animation property names and established renderer terms.


## Class-reference batch 153

Uploaded 12 stencil, subsurface-scattering, texture, and camera-material descriptions; verified all targets in a fresh whole-file PO. Live status is 14,009/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `underytespridning`, `visningsområde`, and `höjdkarta` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv reports the reviewed graphics term `underytespridning`, engine identifiers, and renderer acronyms.


## Class-reference batch 154

Uploaded 12 texture-filter, material-rendering and depth-test descriptions; verified all targets in a fresh whole-file PO. Live status is 14,021/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added reviewed terms for mipmap levels, depth prepass, anisotropic filtering and alpha blending.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv reports only renderer/API terms and code names.


## Class-reference batch 155

Uploaded 12 material, renderer and stencil preset descriptions; verified all targets in a fresh whole-file PO. Live status is 14,033/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `multipelspridning`, `blädderboksanimering`, and `billboardvisning` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) signals accepted renderer names and code properties.


## Class-reference batch 156

Uploaded 12 stencil comparisons and Basis matrix descriptions; verified all targets in a fresh whole-file PO. Live status is 14,045/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added reviewed matrix and transform terms to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a known BBCode parser warning on five links in the Basis entry. Every destination is preserved exactly. `svlang skrivregler` passes; Hunspell-sv reports proper names and math terms.


## Class-reference batch 157

Uploaded eight Basis constructors, determinant and inverse descriptions, and a 2.5D demo title. Verified all targets in a fresh whole-file PO. Live status is 14,053/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added `kvaternion`, `determinant`, `inverterbar matris`, and `Euler-vinkel` to the Godot glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and two known URL parser warnings; both destinations are preserved exactly. `svlang skrivregler` passes; Hunspell-sv only signals proper technical names.


## Class-reference batch 158

Uploaded four Basis scale and Euler-angle descriptions, preserving all GDScript and C# examples verbatim; verified targets in a fresh complete PO. Live status is 14,057/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added Euler-axis and inspector-panel terminology to the glossary.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and three known BBCode parser warnings; all link destinations are preserved exactly. `svlang skrivregler` passes.


## Class-reference batch 159

Uploaded 12 Basis comparison, targeting, orthonormalization, rotation, scaling and interpolation descriptions, preserving code examples verbatim. Verified all targets in a fresh whole-file PO. Live status is 14,069/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added terms for spherical-linear interpolation and colinear vectors.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup and code removed) signals basis/math terms and API fragments only.


## Class-reference batch 160

Uploaded 12 Basis transpose, axis, identity, flip and vector-transform descriptions, preserving code examples verbatim. Verified all targets in a fresh complete PO. Live status is 14,081/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) signals only math and code terms.


## Class-reference batch 161

Uploaded 12 Basis arithmetic, Image and DrawableTexture descriptions; verified all targets in a fresh whole-file PO. Live status is 14,093/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added terms for bitmaps, image transfer and 2D skeleton joints.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API identifiers removed) signals only API code fragments.


## Class-reference batch 162

Uploaded 12 2D and 3D skeleton bone descriptions; verified them in a fresh whole-file PO. Live status is 14,105/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added bone, rest-pose, bone-angle, bone-length and gizmo terms.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv signals are markup fragments and project UI vocabulary.


## Class-reference batch 163

Uploaded 12 Skeleton3D attachment and modifier descriptions; verified all targets in a fresh complete PO. Live status is 14,117/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and one low-severity boundary notice for a string that begins with `[NodePath]`; `svlang skrivregler` passes.


## Class-reference batch 164

Uploaded 12 skeleton profile, bone-skin scale and twist modifier descriptions; verified all targets in a fresh whole-file PO. Live status is 14,129/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added terms for bone skin scaling and twist interpolation.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` reports no errors and a low-severity start-boundary notice where the source begins with text before `[BoneTwistDisperser3D]`; `svlang skrivregler` passes.


## Class-reference batch 165

Uploaded 12 settings for the bone-twist disperser; verified them in a fresh whole-file PO. Live status is 14,141/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy --terminology` and `svlang skrivregler` pass. Hunspell-sv (markup/API names removed) signals only reviewed skeleton terminology and boolean values.


## Class-reference batch 166

Uploaded 12 bool and skeleton-twist descriptions in a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,151/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added boolean and short-circuit terminology, and reviewed skeleton compounds.

Validation: `svlang skrivregler` passes; Hunspell-sv (markup/API names removed) finds only reviewed compounds and API/operator terminology; repeated-letter scan finds no triple-letter sequences. `l10n-lint` reports a false URL warning for a BBCode hyperlink; the URL was compared directly and is intact. `msgfmt --check` passes with the two standard header-default warnings.


## Class-reference batch 167

Uploaded 17 UI control, box collision and button strings using a complete PO file, then verified all targets in a fresh whole-file download. Live status is 14,168/24,695 translated, 2 fuzzy entries, and 72 failing checks. Added UI terminology for text alignment, bounding rectangles, line breaking, text shaping, automatic wrapping and style box margins.

Validation: `l10n-lint --language sv --skip-fuzzy` and `svlang skrivregler` pass; Hunspell-sv found only the technical term `radbryts` and code boolean literals; repeated-letter scan found no triple-letter sequences. Example code blocks are identical to source.


## Class-reference batch 168

Uploaded 25 button theme and Callable descriptions using the complete PO file, then verified every target in a fresh whole-file download. Live status is 14,193/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `l10n-lint --language sv --skip-fuzzy` and `svlang skrivregler` pass; Hunspell-sv surfaced only compounds and technical API terminology; repeated-letter scan found no triple-letter sequences. All example code blocks and newline counts are preserved.


## Class-reference batch 169

Uploaded 18 Callable, tween callback and camera descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,211/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` passes; `l10n-lint --language sv --skip-fuzzy` reports only its BBCode URL parser false positives for two preserved image links and one low-severity source false-friend warning; URLs were directly compared. Hunspell-sv found technical compounds/API names, and repeated-letter scan found no triple-letter sequences. Example code blocks are identical to source.


## Class-reference batch 170

Uploaded 23 camera projection, culling, physical exposure, depth-of-field and camera-feed descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,234/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` passes; `l10n-lint --language sv --skip-fuzzy` reports one false URL-preservation warning for the BBCode Doppler link; URL is unchanged. Hunspell-sv found technical identifiers and compounds only, and repeated-letter scan found no triple-letter sequences.


## Class-reference batch 171

Uploaded 23 camera-feed, CanvasItem and 2D drawing descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,257/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass with one informational boundary notice; Hunspell-sv found technical compounds/API terms only, and repeated-letter scan found no triple-letter sequences. Shader and GDScript examples are preserved exactly.


## Class-reference batch 172

Uploaded 28 CanvasItem drawing and transform descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,285/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found technical identifiers and compounds only, and repeated-letter scan found no triple-letter sequences. Shader formula and example code are preserved exactly.


## Class-reference batch 173

Uploaded 28 CanvasItem coordinate, visibility, layer and material descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,313/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found compounds and technical identifiers only; repeated-letter scan found no triple-letter sequences. Coordinate example code is preserved exactly.


## Class-reference batch 174

Uploaded 28 CanvasItem notification, texture-filter and CanvasLayer descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,341/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass with four informational boundary notices. Hunspell-sv found reviewed technical compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 175

Uploaded 28 CanvasTexture, capsule-shape, CCDIK, CenterContainer and CharacterBody2D descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,369/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found technical terms and compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 176

Uploaded 28 CharacterBody2D/3D collision, motion and glyph data descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,397/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found technical identifiers and compounds only; repeated-letter scan found no triple-letter sequences. The KinematicCollision2D example code is preserved exactly.


## Class-reference batch 177

Uploaded 28 CheckBox, ClassDB and CodeEdit descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,425/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass with one informational boundary notice. Hunspell-sv found technical identifiers and compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 178

Uploaded 28 CodeEdit folding, indentation, line editing and code-completion descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,453/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass with one informational end-boundary notice. Hunspell-sv found technical identifiers and compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 179

Uploaded 28 CodeEdit breakpoint, folding, indentation, brace-completion and signal descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,481/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found reviewed technical compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 180

Uploaded 28 syntax-highlighting, code-completion and CollisionObject2D/3D descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,509/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found technical terms and compounds only; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 181

Uploaded 18 CollisionPolygon and CollisionShape node descriptions as a complete PO file, then verified every target in a fresh whole-file download. Live status is 14,527/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `svlang skrivregler` and focused `l10n-lint --language sv --skip-fuzzy` pass. Hunspell-sv found only proper/API terms; repeated-letter scan found no triple-letter sequences.


## Class-reference batch 182

Uploaded 22 Color descriptions (properties, constructors, hexadecimal conversion, sRGB conversion, and OKHSL components) as a complete PO file, then verified all batch targets in a fresh whole-file download. Live status is 14,551/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 3 URL-preservation warnings caused by Godot BBCode URL syntax; direct URL and markup comparisons confirm all links are preserved. Hunspell-sv flagged only established technical terms and compounds. Swedish prose has no triple-letter sequences; code placeholders such as `RRGGBBAA` remain unchanged.


## Class-reference batch 183

Uploaded 28 ColorPicker, ColorPickerButton, and ColorRect strings as a complete PO file, then verified all batch targets in a fresh whole-file download. Live status is 14,579/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings; three start-boundary notices indicate BBCode/API tokens at the start of Swedish descriptions. Hunspell-sv found only technical/API terms and valid compounds. Triple-letter scan of Swedish prose is clean. Relevant translation-memory matches support “pipett” and “färgpalett”; no dictionary additions were needed.


## Class-reference batch 184

Uploaded 28 mesh, A* grid, audio-effects, and compositor descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,607/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 1 false URL-preservation warning because its BBCode parser includes the link label in the URL token; the full URL href was confirmed identical. Hunspell-sv found technical/API terms and compounds only. Code examples, newlines, URLs, and Swedish prose repeated-letter checks were verified.


## Class-reference batch 185

Uploaded 11 compressed-cubemap and concave-collision-shape descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,618/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found product/API names, file extensions, and established technical compounds; no Swedish-prose triple-letter sequences were found.


## Class-reference batch 186

Uploaded 17 ConfigFile, confirmation-dialog, and Control descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,635/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found API identifiers, file extensions, and established technical compounds; no Swedish-prose triple-letter sequences were found. All code blocks and line breaks were preserved.


## Class-reference batch 187

Uploaded 9 Control drag-and-drop and pointer-method descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,644/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found API identifiers and established compounds; code examples and line breaks were preserved, and Swedish prose has no triple-letter sequences.


## Class-reference batch 188

Uploaded 12 Control tooltip and theme-override descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,656/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found API identifiers and established compounds; code examples and line breaks were preserved, and Swedish prose has no triple-letter sequences.


## Class-reference batch 189

Uploaded 11 Control focus, screen-position, and theme-color descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,667/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found API identifiers and literal setting values; code examples and line breaks were preserved, and Swedish prose has no triple-letter sequences.


## Class-reference batch 190

Uploaded 15 UI-theme, drag-and-drop preview, and size-cache descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,682/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found technical/API terms and valid compounds; example code, line breaks, and Swedish triple-letter scan were checked.


## Class-reference batch 191

Uploaded 21 Control size, focus, mouse behavior, and offset-transform descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,703/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found technical/API identifiers and compounds; line breaks and the Swedish triple-letter scan were checked.


## Class-reference batch 192

Uploaded 13 Control scale, tooltip, and maximum-size/focus-mode descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,716/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found product/API terms and compounds; code examples, line breaks, URL markup, and Swedish triple-letter scan were checked.


## Class-reference batch 193

Uploaded 14 Control focus/mouse modes and input notifications as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,730/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found API terms and compounds; code sample, line breaks, and Swedish triple-letter scan were checked.


## Class-reference batch 194

Uploaded 7 Container size flags and mouse-filter descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,737/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found compounds and technical terminology only; line breaks and Swedish triple-letter scan were checked.


## Class-reference batch 195

Uploaded 13 layout-direction and BoneConstraint descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,750/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found product/API terms and technical compounds; line breaks and Swedish triple-letter scan were checked.


## Class-reference batch 196

Uploaded 18 convex collision-shape and BoneConstraint descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,768/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found technical/API terms and compounds; terminology lookups support `mesh` → “nät”, and prose has no triple-letter sequences.


## Class-reference batch 197

Uploaded 22 CPUParticles2D curve and emission descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,790/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found product/API terms and technical compounds; terminology and spelling review corrected “radiell acceleration”. Line breaks and Swedish triple-letter scan were checked.


## Class-reference batch 198

Uploaded 16 CPUParticles3D properties and Crypto class descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,806/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings, with one informational boundary notice caused by the opening BBCode tag on the AABB description. Hunspell-sv found product/API terms and technical compounds; code examples and line breaks were preserved.


## Class-reference batch 199

Uploaded 18 Crypto, CSG, and C# script descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,824/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings, with a numeric-mismatch false positive for “2-bokstavskod” and one informational BBCode boundary notice. Hunspell-sv found product/API names and technical compounds; code sample, line breaks, and link markup were preserved.


## Class-reference batch 200

Uploaded 2 Cubemap descriptions and template links as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,826/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings, with a URL-preservation warning caused by its BBCode parser including link labels; URL hrefs were verified unchanged. Hunspell-sv found product/API terms and file suffixes; code, line breaks, URL hrefs, and triple-letter scan were checked.


## Class-reference batch 201

Uploaded 2 CubemapArray descriptions and template links as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,828/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings, with a URL-preservation warning due to its BBCode parser including labels; all URL hrefs were verified. Hunspell-sv found product/API terms and file suffixes; line breaks and triple-letter scan were checked.


## Class-reference batch 202

Uploaded 15 Curve resource and property descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,843/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found technical identifiers and generic parameter words only; line breaks and Swedish triple-letter scan were checked.


## Class-reference batch 203

Uploaded 19 Curve3D, CurveTexture, and CurveXYZTexture descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,862/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings, with four informational boundary notices due to opening BBCode tags. Hunspell-sv found technical identifiers and compounds; code examples, line breaks, and Swedish triple-letter scan were checked.


## Class-reference batch 204

Uploaded 8 cylinder, spring-joint, and decal descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,870/24,695 translated, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `svlang skrivregler` reports no findings. `l10n-lint` reports 0 errors and 0 warnings. Hunspell-sv found product/API terms and technical compounds; code examples and line breaks were preserved.

Disk note: old temporary full-file PO snapshots were removed after a quota error while saving the candidate. The verified source and all current work are backed up in Git; local processing resumed from a fresh complete Weblate download.


## Class-reference batch 205

Uploaded 6 dictionary descriptions and documentation entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,876/24,695 translated, 9,819 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` reports no issues on the batch. `svlang skrivregler` reports no findings on the batch. Hunspell-sv found source/code identifiers and English code comments; Swedish compounds and terminology were inspected. All 7 code blocks in the long Dictionary entry and its line breaks were preserved exactly; Swedish prose contains no triple-letter sequences.


## Class-reference batch 206

Uploaded 11 typed Dictionary method descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,887/24,695 translated, 9,808 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` reports no issues on the batch. `svlang skrivregler` reports no findings on the batch. Hunspell-sv candidates were checked; method names, enum constants, placeholders, and identifiers are preserved.


## Class-reference batch 207

Uploaded 16 directory access descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,903/24,695 translated, 9,792 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` found no errors, with three warnings from identifier spans and repeated BBCode `[code]` markup. `svlang skrivregler` reports no findings. Hunspell-sv candidates were reviewed. Code examples and platform/API names are preserved; all prose has no three-identical-letter runs.


## Class-reference batch 208

Uploaded 5 directory metadata descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,908/24,695 translated, 9,787 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, API terms, and code values are preserved. No triple-letter runs occur in Swedish prose.


## Class-reference batch 209

Uploaded 8 directional light, display server, and accessibility entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,916/24,695 translated, 9,779 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no issues on the batch. Hunspell-sv candidates were reviewed. URLs, BBCode API terms, and code values were preserved; no three-identical-letter runs occur in Swedish prose.


## Class-reference batch 210

Uploaded 9 accessibility and clipboard descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,925/24,695 translated, 9,770 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API identifiers and accessibility tool names were preserved. No triple-letter runs occur in Swedish prose.


## Class-reference batch 211

Uploaded 19 clipboard and display server entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,944/24,695 translated, 9,751 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; URLs, platform/API names, and BBCode parameters were preserved. No three-identical-letter runs occur in Swedish prose.


## Class-reference batch 212

Uploaded 10 screen and menu descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,954/24,695 translated, 9,741 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; identifiers and the diagram code block are preserved. No three-identical-letter runs occur in Swedish prose.


## Class-reference batch 213

Uploaded 25 global menu API descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 14,979/24,695 translated, 9,716 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API names and macOS platform notes were preserved. No three-identical-letter runs occur in Swedish prose.


## Class-reference batch 214

Uploaded 23 menu, keyboard, input method, and system theme entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,002/24,695 translated, 9,693 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; URLs, platform/API names, and key codes were preserved. No three-identical-letter runs occur in Swedish prose.


## Class-reference batch 215

Uploaded 6 keyboard layout and picture-in-picture descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,008/24,695 translated, 9,687 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, codes, and API identifiers were preserved.


## Class-reference batch 216

Uploaded 6 additional output and screen description entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,014/24,695 translated, 9,681 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` reports no issues. `svlang skrivregler` flags only the preserved technical density identifier `xxxhdpi` in the code sample; Swedish prose has no three-identical-letter runs. Hunspell-sv candidates were reviewed, and the density code block was preserved exactly.


## Class-reference batch 217

Uploaded 6 screen capture and display metrics descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,020/24,695 translated, 9,675 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; all code samples were preserved exactly. No three-identical-letter runs occur in Swedish prose.


## Class-reference batch 218

Uploaded 10 tablet driver and text-to-speech descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,030/24,695 translated, 9,665 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, driver identifiers, and API codes were preserved.


## Class-reference batch 219

Uploaded 12 screen orientation, toast notification, icon, and status indicator descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,042/24,695 translated, 9,653 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, API identifiers, and key names were preserved.


## Class-reference batch 220

Uploaded 13 speech synthesis and HDR output descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,055/24,695 translated, 9,640 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API identifiers and physical units were preserved.


## Class-reference batch 221

Uploaded 16 HDR and window behavior descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,071/24,695 translated, 9,624 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API names, units, and signal identifiers were preserved.


## Class-reference batch 222

Uploaded 15 window geometry and behavior descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,086/24,695 translated, 9,609 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` reports no issues. `svlang skrivregler` flags only the preserved API identifier `ProgressState`; Swedish prose contains no triple-letter sequences. Hunspell-sv candidates were reviewed, and the code examples and screen diagram are preserved.


## Class-reference batch 223

Uploaded 18 window operations and display feature descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,104/24,695 translated, 9,591 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform lists and protocol URLs were preserved.


## Class-reference batch 224

Uploaded 18 display feature flags and mouse behavior descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,122/24,695 translated, 9,573 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform lists and API identifiers were preserved.


## Class-reference batch 225

Uploaded 9 screen identifier and orientation entries as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,131/24,695 translated, 9,564 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API names and constants were preserved.


## Class-reference batch 226

Uploaded 22 cursor, file dialog, full-screen, and window flag descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,153/24,695 translated, 9,542 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, documentation links, and API identifiers were preserved.


## Class-reference batch 227

Uploaded 23 window flag and window event descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,176/24,695 translated, 9,519 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; platform names, API identifiers, and event labels were preserved.


## Class-reference batch 228

Uploaded 12 toast, V-Sync, and DPI texture descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,188/24,695 translated, 9,507 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API identifiers and BBCode notes were preserved.


## Class-reference batch 229

Uploaded 14 texture import and drawable texture descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,202/24,695 translated, 9,493 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API names, shader identifiers, and format names were preserved.


## Class-reference batch 230

Uploaded 9 editor context menu plugin descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,211/24,695 translated, 9,484 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; all example code blocks and API identifiers were preserved.


## Class-reference batch 231

Uploaded 16 editor context data and debugger plugin descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,227/24,695 translated, 9,468 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; all example code and dictionary key identifiers were preserved.


## Class-reference batch 232

Uploaded 9 editor dock and debugger session descriptions as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,236/24,695 translated, 9,459 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; API identifiers and example code blocks were preserved.


## Class-reference batch 233

Uploaded 23 editor dock properties and events as a complete PO file, then verified every batch target in a fresh whole-file download. Live status is 15,259/24,695 translated, 9,436 empty entries, 2 fuzzy entries, and 72 failing checks.

Validation: `msgfmt --check` passes with the two existing metadata-default warnings. `l10n-lint` and `svlang skrivregler` report no findings on the batch. Hunspell-sv candidates were reviewed; UI labels and API identifiers were preserved.
Batch 234: uploaded 14 reviewed entries; full-file download verified (15,273 translated, 9,422 empty, 2 fuzzy; 24,695 entries).
Batch 235: uploaded 22 reviewed entries; full-file download verified (15,295 translated, 9,400 empty, 2 fuzzy; 24,695 entries).
Batch 236: uploaded 19 reviewed entries; full-file download verified (15,314 translated, 9,381 empty, 2 fuzzy; 24,695 entries).
Batch 237: uploaded 33 reviewed Android permission strings; full-file download verified (15,347 translated, 9,348 empty, 2 fuzzy; 24,695 entries).
Batch 238: uploaded 41 reviewed Android permission strings; full-file download verified (15,388 translated, 9,307 empty, 2 fuzzy; 24,695 entries).
Batch 239: uploaded 42 reviewed Android permission strings; full-file download verified (15,430 translated, 9,265 empty, 2 fuzzy; 24,695 entries).
Batch 240: uploaded 36 reviewed Android permission strings; full-file download verified (15,466 translated, 9,229 empty, 2 fuzzy; 24,695 entries).
Batch 241: uploaded 16 reviewed Android export settings; full-file download verified (15,482 translated, 9,213 empty, 2 fuzzy; 24,695 entries).
Batch 242: uploaded 19 reviewed Apple/custom export platform strings; full-file download verified (15,501 translated, 9,194 empty, 2 fuzzy; 24,695 entries).
Batch 243: uploaded 27 reviewed iOS and Apple signing strings; full-file download verified (15,528 translated, 9,167 empty, 2 fuzzy; 24,695 entries).
Batch 244: uploaded 38 reviewed iOS device and icon strings; full-file download verified (15,566 translated, 9,129 empty, 2 fuzzy; 24,695 entries). l10n-lint retained one punctuation warning on the A12 supported-device list despite colon present in translated list.
Batch 245: uploaded 19 reviewed iOS icon variants; full-file download verified (15,585 translated, 9,110 empty, 2 fuzzy; 24,695 entries).
Batch 246: uploaded 42 reviewed iOS privacy manifest strings; full-file download verified (15,627 translated, 9,068 empty, 2 fuzzy; 24,695 entries).
Batch 247: uploaded 40 reviewed iOS privacy manifest strings; full-file download verified (15,667 translated, 9,028 empty, 2 fuzzy; 24,695 entries).
Batch 248: uploaded 41 reviewed iOS privacy manifest strings; full-file download verified (15,708 translated, 8,987 empty, 2 fuzzy; 24,695 entries).
Batch 249: uploaded 39 reviewed iOS privacy and launch screen strings; full-file download verified (15,747 translated, 8,948 empty, 2 fuzzy; 24,695 entries).
Batch 250: uploaded 24 reviewed Linux/macOS export descriptions; full-file download verified (15,771 translated, 8,924 empty, 2 fuzzy; 24,695 entries).
Batch 251: uploaded 28 reviewed macOS signing and sandbox strings; full-file download verified (15,799 translated, 8,896 empty, 2 fuzzy; 24,695 entries).
Batch 252: uploaded 42 reviewed macOS notarization, permissions and visionOS strings; full-file download verified (15,841 translated, 8,854 empty, 2 fuzzy; 24,695 entries).
Batch 253: uploaded 29 reviewed visionOS and Web export strings; full-file download verified (15,870 translated, 8,825 empty, 2 fuzzy; 24,695 entries).
Batch 254: uploaded 31 reviewed Web and Windows export settings; full-file download verified (15,901 translated, 8,794 empty, 2 fuzzy; 24,695 entries).
Batch 255: uploaded 15 reviewed export plugin and Android dependency strings; full-file download verified (15,916 translated, 8,779 empty, 2 fuzzy; 24,695 entries).
Batch 256: uploaded 27 reviewed export option and Apple embedded platform strings; full-file download verified (15,943 translated, 8,752 empty, 2 fuzzy; 24,695 entries).
Batch 257: uploaded 16 reviewed export preset descriptions; full-file download verified (15,959 translated, 8,736 empty, 2 fuzzy; 24,695 entries).
Batch 258: uploaded 8 reviewed editor dock and file dialog strings; full-file download verified (15,967 translated, 8,728 empty, 2 fuzzy; 24,695 entries).
Batch 259: uploaded 13 reviewed resource import and inspector descriptions; full-file download verified (15,980 translated, 8,715 empty, 2 fuzzy; 24,695 entries).
Batch 260: uploaded 2 reviewed EditorImportPlugin descriptions; code blocks preserved exactly; full-file download verified (15,982 translated, 8,713 empty, 2 fuzzy; 24,695 entries).
Batch 261: uploaded 8 reviewed macOS global-menu API descriptions; code blocks preserved exactly; full-file download verified (15,990 translated, 8,705 empty, 2 fuzzy; 24,695 entries).
Batch 262: uploaded 8 reviewed Dictionary method descriptions; all code samples preserved exactly; full-file download verified (15,998 translated, 8,697 empty, 2 fuzzy; 24,695 entries). l10n-lint reports one false positive on repeated [code] markup.
Batch 263: uploaded 2 reviewed native file-dialog descriptions; GDScript example preserved exactly; full-file download verified (16,000 translated, 8,695 empty, 2 fuzzy; 24,695 entries).
Batch 264: uploaded 2 reviewed global submenu descriptions; system-menu examples preserved exactly; full-file download verified (16,002 translated, 8,693 empty, 2 fuzzy; 24,695 entries).
Batch 265: uploaded 6 reviewed native display/window handle descriptions; API identifiers preserved; full-file download verified (16,008 translated, 8,687 empty, 2 fuzzy; 24,695 entries).
Batch 266: uploaded 3 reviewed DTLS, command palette, and editor debugger descriptions; code samples preserved exactly; full-file download verified (16,011 translated, 8,684 empty, 2 fuzzy; 24,695 entries). l10n-lint source-side 50% example warning suppressed for validation.
Batch 267: uploaded 19 reviewed Android signing, adaptive-icon, and package metadata descriptions; API tokens preserved; full-file download verified (16,030 translated, 8,665 empty, 2 fuzzy; 24,695 entries). l10n-lint flags the source code example character range [code]a-z[/code] as a number-range dash.
Batch 268: uploaded 16 reviewed editor interface and scene API descriptions; code/API markup preserved; full-file download verified (16,046 translated, 8,649 empty, 2 fuzzy; 24,695 entries).
Batch 269: uploaded 15 reviewed editor scene and dialog APIs; code examples and API tokens preserved; full-file download verified (16,061 translated, 8,634 empty, 2 fuzzy; 24,695 entries).
Batch 270: uploaded 15 reviewed editor profile, scene, and 3D gizmo API descriptions; API markup preserved; full-file download verified (16,076 translated, 8,619 empty, 2 fuzzy; 24,695 entries).
Batch 271: uploaded 16 reviewed editor paths, plugin hooks, and gizmo APIs; code examples preserved exactly; full-file download verified (16,092 translated, 8,603 empty, 2 fuzzy; 24,695 entries).
Batch 272: uploaded 16 reviewed editor plugin lifecycle, dock, import, and inspector APIs; code samples and identifiers preserved; full-file download verified (16,108 translated, 8,587 empty, 2 fuzzy; 24,695 entries).
Batch 273: uploaded 16 reviewed editor singleton, dock and project-signal descriptions; API names preserved; full-file download verified (16,124 translated, 8,571 empty, 2 fuzzy; 24,695 entries).
Batch 274: uploaded 16 reviewed inspector property editor APIs and signals; code/API markup preserved; full-file download verified (16,140 translated, 8,555 empty, 2 fuzzy; 24,695 entries).
Batch 275: uploaded 16 reviewed resource conversion, preview, tooltip, and import-option APIs; code samples and identifiers preserved; full-file download verified (16,156 translated, 8,539 empty, 2 fuzzy; 24,695 entries).
Batch 276: uploaded 18 reviewed 3D import options, FBX/glTF importers, and post-import hooks; code samples and identifiers preserved; full-file download verified (16,174 translated, 8,521 empty, 2 fuzzy; 24,695 entries).
Batch 277: uploaded 18 reviewed import preprocessing, editor scripts, editor settings and profiler descriptions; code examples and keys preserved; full-file download verified (16,192 translated, 8,503 empty, 2 fuzzy; 24,695 entries).
Batch 278: uploaded 18 reviewed editor profiler, FileSystem, scene-tree, and 2D editor settings; identifiers preserved; full-file download verified (16,210 translated, 8,485 empty, 2 fuzzy; 24,695 entries).
Batch 279: uploaded 18 reviewed 2D/3D editor camera and navigation settings; API markup preserved; full-file download verified (16,228 translated, 8,467 empty, 2 fuzzy; 24,695 entries). Note source labels far/near clip distances as degrees, though surrounding descriptions specify distance.
Batch 280: uploaded 21 reviewed 3D editor pan and gizmo settings; class/member/code references preserved; full-file download verified (16,249 translated, 8,446 empty, 2 fuzzy; 24,695 entries).
Batch 281: uploaded 20 reviewed 3D gizmo colors/shapes and animation settings; class/code markup preserved; full-file download verified (16,269 translated, 8,426 empty, 2 fuzzy; 24,695 entries).
Batch 282: uploaded 21 reviewed animation snapping, VU meter, editor navigation, shader reopening and graph color settings; markup preserved; full-file download verified (16,290 translated, 8,405 empty, 2 fuzzy; 24,695 entries).
Batch 283: uploaded 21 reviewed visual shader graph colors, remote deployment and terminal settings; markup preserved; full-file download verified (16,311 translated, 8,384 empty, 2 fuzzy; 24,695 entries).
Batch 284: uploaded 19 reviewed remote file-server, Blender/FBX import, quick-open, input, accessibility and dialog settings; markup and literal path lists preserved; full-file download verified (16,330 translated, 8,365 empty, 2 fuzzy; 24,695 entries).
Batch 285: uploaded 22 reviewed editor display, redraw, save, window, V-Sync and font settings; markup preserved; full-file download verified (16,352 translated, 8,343 empty, 2 fuzzy; 24,695 entries).
Batch 286: uploaded 21 reviewed editor fonts, language, timers and inspector settings; markup preserved; full-file download verified (16,373 translated, 8,322 empty, 2 fuzzy; 24,695 entries). l10n-lint reports two URL-preservation false positives because its URL parser includes the localized link label; links are intact.
Batch 287: uploaded 21 reviewed inspector coloring/resources, multiple windows, theme and touchscreen settings; markup preserved; full-file download verified (16,394 translated, 8,301 empty, 2 fuzzy; 24,695 entries). l10n-lint has one URL-preservation false positive for the localized anchor; URL and link markup are intact.
Batch 288: uploaded 21 reviewed mobile editor, update/network, language server, project naming and output panel settings; markup and code sample preserved; full-file download verified (16,415 translated, 8,280 empty, 2 fuzzy; 24,695 entries). l10n-lint has one URL-preservation false positive for the localized anchor; URL and link markup are intact.
Batch 289: uploaded 21 reviewed project launch/window, script editor, file search, text wrapping and navigation settings; markup preserved; full-file download verified (16,436 translated, 8,259 empty, 2 fuzzy; 24,695 entries).
Batch 290: uploaded 21 reviewed script editor separators, completion, external editor and script list settings; API markup and literal separator characters, including pipe, preserved; full-file download verified (16,457 translated, 8,238 empty, 2 fuzzy; 24,695 entries).
Batch 291: uploaded 21 reviewed script editor markers, syntax colors, text placeholders and VCS keys; markup preserved; full-file download verified (16,478 translated, 8,217 empty, 2 fuzzy; 24,695 entries).
Batch 292: uploaded 21 reviewed Version Control username, inspector numeric controls and syntax highlighter APIs; markup preserved; full-file download verified (16,499 translated, 8,196 empty, 2 fuzzy; 24,695 entries).
Batch 293: uploaded 19 reviewed editor notifications, undo history and Version Control methods; code sample and API markup preserved; full-file download verified (16,518 translated, 8,177 empty, 2 fuzzy; 24,695 entries).
Batch 294: uploaded 11 reviewed Version Control credentials, staging and diff helper descriptions; API markup preserved; full-file download verified (16,529 translated, 8,166 empty, 2 fuzzy; 24,695 entries).
Batch 295: uploaded 11 reviewed ENet host, peer and packet descriptions; markup preserved; full-file download verified (16,540 translated, 8,155 empty, 2 fuzzy; 24,695 entries).
Batch 296: uploaded 10 reviewed DTLS, ENet event/client/server, NAT and traffic-throttle descriptions; markup preserved; full-file download verified (16,550 translated, 8,145 empty, 2 fuzzy; 24,695 entries).
Batch 297: uploaded 18 reviewed Engine metadata, backtraces, architecture, version info and singleton APIs; markup and code examples preserved; full-file download verified (16,568 translated, 8,127 empty, 2 fuzzy; 24,695 entries).
Batch 298: uploaded 19 reviewed Engine copyright/donor data, frame counters, physics timing and debugger methods; inline code and full code examples preserved; full-file download verified (16,587 translated, 8,108 empty, 2 fuzzy; 24,695 entries). l10n-lint has one URL-preservation false positive for a translated link label; URL and markup remain intact.
Batch 299: uploaded 25 reviewed debugger, Environment, tone-mapping, fog, and glow descriptions; API references, BBCode and inline code values preserved; full-file download verified (16,610 translated, 8,083 empty, 2 fuzzy; 24,695 entries). l10n-lint reports one URL-preservation false positive for the translated aerial-perspective link label; URL and markup remain intact. svlang writing rules pass; hunspell-sv reported only technical compounds and identifiers for manual review; no triple-letter sequences found.
Batch 300: uploaded 29 reviewed glow, ambient-occlusion, screen-space reflection, and tone-mapping descriptions; API references and inline code values preserved; full-file download verified (16,639 translated, 8,054 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports only technical terms and names for manual assessment; no triple-letter sequences found.
Batch 301: uploaded 20 reviewed external texture, inverse-kinematics, and FastNoiseLite descriptions; code values, API references, and URLs preserved; full-file download verified (16,659 translated, 8,034 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical terms and proper names for manual assessment; no triple-letter sequences found.
Batch 302: uploaded 16 reviewed fog models, FBX document handling, file API and binary serialization descriptions; inline code and API references preserved; full-file download verified (16,675 translated, 8,018 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical terms and product names for manual assessment; no triple-letter sequences found.
Batch 303: uploaded 18 reviewed CSV, extended file attribute, and FileAccess descriptions; code examples, API references, and inline literals preserved; full-file download verified (16,693 translated, 8,000 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports literal platform identifiers and technical terms; no triple-letter sequences found.
Batch 304: uploaded 19 reviewed FileAccess attributes, positioning, integer storage and float storage descriptions; API references, literals, and the 16-bit example code blocks preserved; full-file download verified (16,712 translated, 7,981 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports platform names and technical forms for manual assessment; no triple-letter sequences found.
Batch 305: uploaded 20 reviewed FileAccess text/binary serialization and permission descriptions; code values and API references preserved; full-file download verified (16,732 translated, 7,961 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical vocabulary and build identifiers; no triple-letter sequences found. The endianness link and URL remain intact; l10n-lint's URL parser treats its translated link label as part of the URL and reports a false positive.
Batch 306: uploaded 20 reviewed UNIX permission-bit and FileDialog descriptions; code values, API references, and the thumbnail example were preserved; full-file download verified (16,752 translated, 7,941 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports file extensions and technical terms; no triple-letter sequences found.
Batch 307: uploaded 20 reviewed FileDialog settings, filters, and native-dialog behavior; API references and code-formatted filter values preserved; full-file download verified (16,772 translated, 7,921 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports platform names and technical compounds; no triple-letter sequences found.
Batch 308: uploaded 20 reviewed FileDialog file-view modes, toolbar actions, favorites, and icon settings; API references preserved; full-file download verified (16,792 translated, 7,901 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports one technical compound for manual assessment; no triple-letter sequences found.
Batch 309: uploaded 20 reviewed FileDialog icons, FileSystemDock API descriptions, and floating-point type guidance; inline code values and API references preserved; full-file download verified (16,812 translated, 7,881 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical compounds and product names; no triple-letter sequences found.
Batch 310: uploaded 20 reviewed float comparison and multiplication descriptions, plus FlowContainer alignment and spacing; examples, code values, and API references preserved; full-file download verified (16,832 translated, 7,861 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical vocabulary; no triple-letter sequences found.
Batch 311: uploaded 20 reviewed FlowContainer, volumetric fog and FoldableContainer descriptions; API references and code values preserved; full-file download verified (16,852 translated, 7,841 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical names and compounds; no triple-letter sequences found.
Batch 312: uploaded 20 reviewed FoldableContainer title, icon, sound, and background descriptions; API references preserved; full-file download verified (16,872 translated, 7,821 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports a technical compound; no triple-letter sequences found.
Batch 313: uploaded 20 reviewed FoldableGroup and font drawing/measurement descriptions; API references, emphasis tags, and names preserved; full-file download verified (16,892 translated, 7,801 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; hunspell-sv reports technical terms and identifiers; no triple-letter sequences found.
Batch 314: uploaded 18 reviewed font palettes, OpenType variations, glyph metadata and FontFile descriptions; API references, URLs, and embedded code samples preserved; full-file download verified (16,910 translated, 7,783 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; l10n-lint reports one URL-parser false positive for a translated link label; hunspell-sv reports technical vocabulary and file-format identifiers; no triple-letter sequences found.
Batch 315: uploaded 20 reviewed font rendering options, OpenType variation metadata, framebuffer caching, and fuzzy search descriptions; inline values and code examples preserved; full-file download verified (16,930 translated, 7,763 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; one l10n-lint URL-parser false positive for a translated link label; hunspell-sv reports technical vocabulary; no triple-letter sequences found.
Batch 316: uploaded 20 reviewed fuzzy-search settings, matching results and GDExtension basics; API references preserved; full-file download verified (16,950 translated, 7,743 empty, 2 fuzzy; 24,695 entries). l10n-lint and svlang writing rules pass; one l10n-lint URL-parser false positive for a translated link label; hunspell-sv reports technical terms; no triple-letter sequences found.
Batch 317: uploaded 20 reviewed GDExtension and GDScript reference entries; API references, BBCode and the code example were preserved; complete-file download verified (16,970 translated, 7,723 empty, 2 fuzzy; 24,695 entries). `l10n-lint` and `svlang skrivregler` pass; Hunspell-sv reports only API/product identifiers and a technical loanword; `msgfmt --check` passes with the expected initial header metadata warnings on the uploaded catalog. No three-identical-letter sequences found in Swedish prose.
Batch 318: uploaded 14 reviewed GDScript language-server and URI helper entries with batch 320; complete-file download verified (16,987 translated, 7,706 empty, 2 fuzzy; 24,695 entries). Full example preserved. `l10n-lint`, `svlang skrivregler`, Hunspell-sv review, and `msgfmt --check` completed; no three-identical-letter sequences in Swedish prose.
Batch 319: 9 physics joint and quaternion-target entries were staged locally; Weblate still had them empty after the earlier upload. They were uploaded with batch 325 and verified in a complete-file download (17,028 translated, 7,665 empty, 2 fuzzy; 24,695 entries).
Batch 320: uploaded 3 deprecated angular motor torque-limit notices with batch 318; see the verified full-catalog counts recorded for batch 318.
Batch 321: uploaded 6 reviewed Jolt linear-force and deprecated-drive notices. Full-file download verified; see verified full catalog; 2 fuzzy; 24,695 entries. `l10n-lint`, `svlang skrivregler`, Hunspell-sv review, and `msgfmt --check` completed; no three-identical-letter sequences in Swedish prose.
Batch 322: uploaded 6 reviewed angular-drive parameter and flag notices. Full-file download verified; see verified full catalog; 2 fuzzy; 24,695 entries. `l10n-lint`, `svlang skrivregler`, Hunspell-sv review, and `msgfmt --check` completed; no three-identical-letter sequences in Swedish prose.
Batch 323: uploaded 3 reviewed 2D geometry descriptions; Bresenham URL and code example preserved. Full-file download verified; see verified full catalog; 2 fuzzy; 24,695 entries. `l10n-lint`, `svlang skrivregler`, Hunspell-sv review, and `msgfmt --check` completed; no three-identical-letter sequences in Swedish prose.
Batch 324: uploaded 4 reviewed polygon orientation/intersection and inflate/deflate descriptions; complete GDScript/C# examples preserved. Full-file download verified; 17,006 translated, 7,687 empty; 2 fuzzy; 24,695 entries. `l10n-lint`, `svlang skrivregler`, Hunspell-sv review, and `msgfmt --check` completed; no three-identical-letter sequences in Swedish prose.
Batch 326: uploaded 12 reviewed visibility-range, global-illumination, and glTF accessor descriptions; full-file download verified (17,040 translated, 7,653 empty, 2 fuzzy; 24,695 entries). `l10n-lint` and `svlang skrivregler` pass; Hunspell-sv hits were reviewed as API/glTF terms and compounds; no three-identical-letter sequences found. Swedish TM was checked for accessor terminology and FOSS term resources were searched for matching graphics terms.
Batch 327: uploaded 12 reviewed glTF accessor descriptions; enum values, API names, capitalization and format tokens preserved. Full-file download verified (17,052 translated, 7,641 empty, 2 fuzzy; 24,695 entries). `l10n-lint` and `svlang skrivregler` pass; Hunspell hits were reviewed as glTF/API terms; no triple-identical-letter sequences.
Batch 328: uploaded 12 reviewed glTF accessor and component-type descriptions; enum names, numeric values and code markup preserved. Complete-file download verified (17,064 translated, 7,629 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 329: uploaded 12 reviewed glTF component-type and buffer-view descriptions; code values, format keys and API markup preserved. Complete-file download verified (17,076 translated, 7,617 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 330: uploaded 12 reviewed glTF buffer-view and camera properties; URLs, code values, and API markup preserved. Complete-file download verified (17,088 translated, 7,605 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 331: uploaded 12 previously empty entries from the earliest catalog gaps, including Apple API notices, translation-parser documentation, expression/file examples, and glTF camera text. All code blocks preserved exactly; complete-file download verified (17,100 translated, 7,593 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 332: uploaded 12 reviewed GLTFDocument, data import/export, extension and JSON pointer descriptions; API markup preserved. Complete-file download verified (17,112 translated, 7,581 empty, 2 fuzzy; 24,695 entries). `l10n-lint` reports no errors (one informational boundary signal for a translated guide title), `svlang skrivregler` reports no findings, and Hunspell-sv hits were reviewed; no triple-identical-letter sequences. Swedish TM/FOSS terminology resources were checked for glTF and JSON pointer usage.
Batch 333: uploaded 12 reviewed glTF export image, visibility, and root-node settings. The upload used conflict mode `replace-translated` to apply the verified punctuation correction in one existing target. Full-file download verified (17,124 translated, 7,569 empty, 2 fuzzy; 24,695 entries). Final `l10n-lint` has 0 errors/warnings; `svlang skrivregler` reports no findings; Hunspell-sv hits were reviewed; no triple-identical-letter sequences.
Batch 334: uploaded 12 reviewed glTF visibility modes and GLTFDocumentExtension export hooks; engine/API markup and JSON pointer terminology preserved. Full-file download verified (17,136 translated, 7,557 empty, 2 fuzzy; 24,695 entries). `l10n-lint` (0 issues), `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 335: uploaded 12 reviewed GLTFDocumentExtension import hooks and resource import behavior; JSON pointer terminology and Godot API markup preserved. Complete-file download verified (17,148 translated, 7,545 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 336: uploaded 12 reviewed glTF image-export hooks, light properties and mesh data methods. MIME types, API references and identifiers preserved. Complete-file download verified (17,160 translated, 7,533 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 337: uploaded 12 reviewed GLTFMesh and GLTFNode descriptions, including node paths, child indices, and additional per-node data. Godot API markup preserved. Complete-file download verified (17,172 translated, 7,521 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 338: uploaded 12 reviewed glTF node fields and GLTFObjectModelProperty documentation; JSON pointer terminology, NodePaths, and Godot identifiers preserved. Complete-file download verified (17,184 translated, 7,509 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 339: uploaded 12 reviewed glTF object model and property mapping strings; NodePath and JSON pointer details preserved. Complete-file download verified (17,196 translated, 7,497 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 340: uploaded 12 reviewed glTF object model and scalar/vector/matrix type descriptions; [code] markup, format names and numeric types preserved. Full-file download verified (17,208 translated, 7,485 empty, 2 fuzzy; 24,695 entries). `l10n-lint` reported one duplicate-word signal for repeated [code] tags in the bool description; source and target both have exactly six matching tags. `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 341: uploaded 12 reviewed glTF integer model type and OMI_physics_body descriptions; type names, values, units and API identifiers preserved. Complete-file download verified (17,220 translated, 7,473 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 342: uploaded 12 reviewed glTF physics body and collision-shape entries; units, enum literals, extension names and API references preserved. Full-file download verified (17,232 translated, 7,461 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 343: uploaded 12 reviewed glTF physics-shape descriptions and skeleton-node mappings; shape literals, dimensions and API markup preserved. Complete-file download verified (17,244 translated, 7,449 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 344: uploaded 12 reviewed glTF extension, GLTFState, buffer, node, and animation descriptions; API references, values and serialization details preserved. Complete-file download verified (17,256 translated, 7,437 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 345: uploaded 12 reviewed GLTFState collections, camera/light/mesh/skeleton accessors, and binary-image handling descriptions. API indices and names preserved. Complete-file download verified (17,268 translated, 7,425 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 346: uploaded 12 reviewed GLTFState image, sampler, import-mode, file-path and scene-root descriptions. API values and code references preserved. Complete-file download verified (17,280 translated, 7,413 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 347: uploaded 12 reviewed binary-image import modes, Texture2D references and texture sampler descriptions. Godot import behavior, file locations and API references preserved. Complete-file download verified (17,292 translated, 7,401 empty, 2 fuzzy; 24,695 entries). `l10n-lint` (0 issues), `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.
Batch 348: uploaded 12 reviewed GodotInstance lifecycle and GPUParticles2D descriptions. API calls, focus/pause semantics, collision behavior and rendering-thread warning preserved. Complete-file download verified (17,304 translated, 7,389 empty, 2 fuzzy; 24,695 entries). `l10n-lint`, `svlang skrivregler`, Hunspell-sv review and `msgfmt --check` completed; no triple-identical-letter sequences.

## Class-reference batch 349 — 2026-12-05

Twelve particle-system strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by downloading the complete catalog again. Current counts: 17,316 translated, 7,377 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 issues; `svlang skrivregler` 0 issues; `msgfmt --check` passes with only missing initial PO header metadata warnings. Hunspell flags are API/code terms plus the reviewed compound `partikelskuggaren`; no triple-identical-letter Swedish words found in the batch.

## Class-reference batch 350 — 2026-12-05

Twelve 3D particle-system strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by downloading the complete catalog. A source-ending quotation mark mismatch was corrected and explicitly re-uploaded with translated-string replacement enabled; the exact live target was verified. Current counts: 17,328 translated, 7,365 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 351 — 2026-12-05

Twelve particle billboard/alignment and 3D-attractor strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing Godot terminology for `attraktor` was followed. Current counts: 17,340 translated, 7,353 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are technical terms/API names; no triple-identical-letter Swedish words found in the batch.

## Class-reference batch 352 — 2026-12-05

Twelve particle-attractor and collision-shape entries were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,352 translated, 7,341 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names and Godot-specific terms. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 353 — 2026-12-05

Twelve heightfield, signed-distance collision, and color-gradient strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. `Bake` follows the glossary's `Baka`. Current counts: 17,364 translated, 7,329 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names/technical compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 354 — 2026-12-05

Twelve gradient color-space, interpolation, and texture strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,376 translated, 7,317 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names/technical terms. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 355 — 2026-12-05

Twelve graph editor, port hit-area, and connection API strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Code examples and API identifiers were preserved. Current counts: 17,388 translated, 7,305 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are code/API tokens and a few reviewed Godot compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 356 — 2026-12-05

Twelve graph connection/list and GraphEdit toolbar strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. All embedded code examples and API identifiers were preserved. Current counts: 17,400 translated, 7,293 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are code/API tokens and markup fragments. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 357 — 2026-12-05

Twelve GraphEdit navigation and movement-signal strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Key names, action identifiers and embedded code were preserved. Current counts: 17,412 translated, 7,281 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API/code tokens and markup fragments. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 358 — 2026-12-05

Twelve GraphEdit selection signals, grid styles, and connection colors were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,424 translated, 7,269 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API/code tokens and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 359 — 2026-12-05

Twelve GraphEdit highlighting, toolbar icons, and GraphElement behavior strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,436 translated, 7,257 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup fragments. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 360 — 2026-12-05

Twelve GraphElement selection, dragging, resizing, and GraphFrame strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,448 translated, 7,245 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 361 — 2026-12-05

Twelve GraphFrame structure, sizing, title-bar, tint, and StyleBox strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Current counts: 17,460 translated, 7,233 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and a few reviewed compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 362 — 2026-12-05

Twelve GraphNode class, slot, and input/output port strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing `slot`→`plats` terminology in the catalog was followed. Current counts: 17,472 translated, 7,221 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 363 — 2026-12-05

Twelve GraphNode slot, title-bar, and port property strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing `slot`→`plats` terminology was followed. Current counts: 17,484 translated, 7,209 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 364 — 2026-12-05

Twelve GraphNode slot textures, enabled sides, connection types, focus/accessibility modes, and style strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing `slot`→`plats` terminology was followed. Current counts: 17,496 translated, 7,197 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 365 — 2026-12-05

Twelve GraphNode style and GridContainer/GridMap entries were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. GridMap array terminology follows existing Godot translations. Current counts: 17,508 translated, 7,185 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and markup. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 366 — 2026-12-05

Twelve GridMap octant, baked mesh/lightmap, and collision-debug strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. GridMap array terminology follows existing Godot translations. Current counts: 17,520 translated, 7,173 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and technical compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 367 — 2026-12-05

Fourteen GridMap editor, 2D physics joint, and HashingContext strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Embedded code examples were preserved byte-for-byte; only surrounding prose was translated. Current counts: 17,534 translated, 7,159 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and technical compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 368 — 2026-12-05

Twelve BoxContainer/FlowContainer, heightmap physics, and physics-joint strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The heightmap code example was preserved byte-for-byte. Current counts: 17,546 translated, 7,147 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes with initial PO header metadata warnings. Hunspell flags are API names, code tokens, and technical compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 369 — 2026-12-05
Twelve HingeJoint, HMACContext, and horizontal UI-control strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. HMAC code examples were preserved byte-for-byte. Current counts: 17,558 translated, 7,135 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; its unknown list consists mainly of API/code identifiers and technical compounds. No triple-identical-letter Swedish words found in the batch.

## Class-reference batch 370 — 2026-12-05
Twelve HSplitContainer, HTTPClient, and HTTP status-code strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Embedded code examples were preserved byte-for-byte. Current counts: 17,570 translated, 7,123 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors; one URL-preservation warning caused by the literal MDN markup/link being parsed together; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are technical names/terms. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 371 — 2026-12-05
Twelve HTTPRequest, download handling, inverse-kinematics, and Image strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Both long HTTPRequest code-example blocks were preserved byte-for-byte. Current counts: 17,582 translated, 7,111 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are technical names and compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 372 — 2026-12-05
Twelve Image pixel-blending, compression, metrics, and mipmap strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Terminology follows the Godot glossary (`VRAM-komprimering`, `mipmap`). Current counts: 17,594 translated, 7,099 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are format names, API terms, code values, and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 373 — 2026-12-05
Twelve image mipmap, color-space, BMP/DDS/OpenEXR/KTX/SVG/TGA loading, alpha, and resize strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Terminology follows the Godot glossary for mipmaps, cubemaps, and texture arrays. Current counts: 17,606 translated, 7,087 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings when excluding its false-positive URL-preservation parser warning on the unchanged KTX markup; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are format names, code/parameter values, and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 374 — 2026-12-05
Twelve image resize, save, pixel-setting, and color-space strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Pixel-setting code examples were preserved byte-for-byte. Current counts: 17,618 translated, 7,075 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API/code identifiers, format names, and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 375 — 2026-12-05
Twelve OpenGL, half-precision, S3TC/BPTC, and ETC2 image texture format descriptions were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Format identifiers and external link markup were preserved. Current counts: 17,630 translated, 7,063 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its false-positive URL-preservation parser rule skipped for unchanged BPTC link markup; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are format names, API terms, and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 376 — 2026-12-05
Twelve ETC2, S3TC, ASTC, and OpenGL integer texture-format descriptions were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Texture format identifiers and link markup were retained. Current counts: 17,642 translated, 7,051 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its duplicate-word rule skipped for false positives on repeated `[code]...[/code]` markup; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are format names, API/code identifiers, and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 377 — 2026-12-05
Twelve OpenGL integer, ASTC, mipmap interpolation, alpha, and luminance strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Texture identifiers and link markup were retained. Current counts: 17,654 translated, 7,039 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its duplicate-word rule skipped for false positives on repeated `[code]...[/code]` markup; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API/code identifiers and technical terms. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 378 — 2026-12-05
Twelve image-channel, sRGB, ASTC quality, and texture-loading strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. ASTC block sizes and channel identifiers were retained. Current counts: 17,666 translated, 7,027 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are format terms and API identifiers. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 379 — 2026-12-05
Twelve color-map, image-texture, layered-texture, ImmediateMesh, and ImporterMesh strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. All code blocks were preserved byte-for-byte. Godot mesh terminology (`nät`, `hörnpunkt`) was followed. Current counts: 17,678 translated, 7,015 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API/code identifiers and compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 380 — 2026-12-05
Twelve ImporterMesh and Input singleton/action strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The Input Map path follows the established localized editor labels `Indatakarta` and `Projekt > Projektinställningar`. Current counts: 17,690 translated, 7,003 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its false-positive SDL URL-preservation parser rule skipped; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API names and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 381 — 2026-12-05
Twelve Input singleton, accelerometer, gyroscope, and gamepad information strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The orientation code sample was preserved byte-for-byte; sensor and platform requirements were retained. Current counts: 17,702 translated, 6,991 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its false-positive SDL URL-preservation parser rule skipped; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API, platform, and sensor terms. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 382 — 2026-12-05
Twelve joypad touchpad, vibration, mouse, magnetometer, and capability strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The 0.1-second interval uses the Swedish decimal comma. Current counts: 17,714 translated, 6,979 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its numeric-mismatch rule skipped for the localized decimal comma; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are API terms and compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 383 — 2026-12-05
Twelve action-press/release, gamepad button, sensor calibration, and key-input strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The joypad-button and key-input code examples were preserved byte-for-byte, as were documentation links. Current counts: 17,726 translated, 6,967 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are code and API identifiers. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 384 — 2026-12-05
Twelve keyboard/mouse input, cursor, orientation, gyroscope calibration, and device-filter strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Input code examples and documentation links were preserved. Established Godot lossless/lossy terminology was followed. Current counts: 17,738 translated, 6,955 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with false-positive URL-preservation parser rule skipped for unchanged links; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are code and API identifiers. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 385 — 2026-12-05
Twelve gyroscope calibration, vibration, handheld haptics, input-emulation, cursor, and input-event strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Gyroscope code examples were preserved byte-for-byte; platform notes and permission requirements were retained. Current counts: 17,750 translated, 6,943 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes. Hunspell-sv was run; remaining unknowns are code/API identifiers and terms within code examples. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 386 — 2026-12-05
Twelve InputEvent titles, action matching, key-repeat behavior, and emulated-device ID strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Input event/API identifiers and documentation links were retained. Current counts: 17,762 translated, 6,931 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only API/code tokens and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 387 — 2026-12-05
Twelve InputEvent action, viewport, touch gesture, mouse/gamepad device-ID, and button strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. The localized editor path `Projekt > Projektinställningar > Indatakarta` was applied consistently. Current counts: 17,774 translated, 6,919 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only API/type and specialized terminology. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 388 — 2026-12-05
Twelve joystick-axis, keyboard-key, key-label, key-location, and magnify-gesture strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Keyboard diagrams and code samples were preserved byte-for-byte; key identifiers remain unchanged. Current counts: 17,786 translated, 6,907 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only API/code tokens and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 389 — 2026-12-05
Twelve magnify gesture and MIDI input, channel, controller, instrument, note, pressure, and velocity strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. MIDI example code was preserved byte-for-byte, and all external links retained. Current counts: 17,798 translated, 6,895 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with false-positive URL-preservation parser rule skipped for unchanged MIDI links; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only API/code tokens and MIDI terminology. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 390 — 2026-12-05
Twelve mouse-button, mouse-motion, relative/screen velocity, Wear OS rotary-input, and touch-gesture strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing stretch-mode and input-setting terminology was retained. Current counts: 17,810 translated, 6,883 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports API names and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 391 — 2026-12-05
Twelve screen-drag, screen-touch, touch-position/velocity, and long-press strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing stretch-mode and screen-relative terminology was retained. Current counts: 17,822 translated, 6,871 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only code tokens and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 392 — 2026-12-05
Twelve keyboard shortcut/modifier, InputMap, placeholder scene, and integer-type strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Integer examples were preserved byte-for-byte; the editor label uses the established `Kommandopalett` terminology. Current counts: 17,834 translated, 6,859 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports code tokens and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 393 — 2026-12-05
Twelve bitwise integer, network-adapter, ItemList, selection, and scroll strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Code samples were preserved byte-for-byte; the 2's-complement link was retained unchanged. Current counts: 17,846 translated, 6,847 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings with its false-positive URL-preservation parser rule skipped for unchanged markup; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports code tokens and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 394 — 2026-12-05
Twelve ItemList selection, auto-translation, language, indexing, clipping, and scroll-hint strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Item index ranges and setting identifiers were preserved. Current counts: 17,858 translated, 6,835 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only English code tokens. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 395 — 2026-12-05
Twelve ItemList wrapping, mouse signal, selection, and scroll-indicator strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing `rullningsindikator` terminology was used consistently. Current counts: 17,870 translated, 6,823 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only code tokens. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 396 — 2026-12-05
Twelve ItemList text colors, horizontal scrollbar margins, scroll hints, and focus/hover sounds were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing scroll-indicator terminology was retained. Current counts: 17,882 translated, 6,811 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports only API/markup tokens. No triple-identical-letter Swedish prose words found in the batch.

## Class-reference batch 397 — 2026-12-05
Twelve ItemList style/signal and SkeletonModifier3D inverse-kinematics strings were translated locally from the complete current Weblate PO, uploaded as a full PO, and verified by a second full download. Existing style identifiers and bone-chain terminology were retained. Current counts: 17,894 translated, 6,799 empty, 2 fuzzy of 24,695. Validation: `l10n-lint` 0 errors/warnings; `svlang skrivregler` 0 findings; `msgfmt --check` passes; Hunspell-sv reports API terms and technical compounds. No triple-identical-letter Swedish prose words found in the batch.

## Class reference batch 398 — 2026-12-05

Translated 12 additional entries in the full Godot Class Reference catalog. Uploaded the complete PO file to Hosted Weblate and downloaded it again for verification. The server accepted 12 entries; verified catalog counts are 17,906 translated, 6,787 empty, and 2 fuzzy out of 24,695.

The local candidate and downloaded file agree on these counts. Local review used l10n-lint, svlang, msgfmt, Hunspell-sv, and the repeated-letter scan; no lint or writing-rule findings and no Swedish prose words with three identical consecutive letters. Hunspell flags a few technical compounds and code identifiers for manual review.

## Class reference batch 399 — 2026-12-05

Translated 12 Java/Android and JavaScript bridge entries in the complete Godot Class Reference catalog. Uploaded the full PO and verified it with a second full download. Weblate accepted 12 entries; verified counts: 17,918 translated, 6,775 empty, 2 fuzzy of 24,695.

Validation: l10n-lint reports 0 errors (it notes one link-label difference while the original URL and link markup are preserved); svlang writing rules pass; msgfmt passes; Hunspell-sv was reviewed for technical identifiers; no Swedish prose words with three identical consecutive letters were found. Code examples and formatting were preserved.

## Class reference batch 400 — 2026-12-05

Translated 12 JavaScript bridge and 2D/3D physics joint entries in the complete Class Reference catalog. Uploaded the whole PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 17,930 translated, 6,763 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 errors (one link-label warning; all URL targets are unchanged); svlang writing rules pass; msgfmt passes; Hunspell-sv was reviewed for code and API identifiers; no Swedish prose words with triple identical letters. Code examples and markup were preserved.

## Class reference batch 401 — 2026-12-05

Translated 12 physics joint and JSON class entries. Uploaded the complete PO file and verified it from Weblate with a fresh full download. Weblate accepted 12 entries; verified counts: 17,942 translated, 6,751 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed (findings are code, API names, or untranslated example comments); no Swedish prose words with three identical consecutive letters. Embedded examples were retained.

## Class reference batch 402 — 2026-12-05

Translated 12 JSON, JSONRPC, kinematic collision, and Label entries in the complete Class Reference catalog. Uploaded the full PO and verified with a new full download. Weblate accepted 12 entries; verified counts: 17,954 translated, 6,739 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv findings were reviewed as API/code terms; no Swedish prose words with three identical consecutive letters.

## Class reference batch 403 — 2026-12-05

Translated 12 Label properties covering glyph bounds, font sizing, wrapping, alignment, paragraph separators, and clipping. Uploaded the complete PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 17,966 translated, 6,727 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with remaining tokens being API identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 404 — 2026-12-05

Translated 12 Label and Label3D properties covering text alignment, character count, clipping, outlines, paragraph spacing, and billboard behavior. Uploaded the full PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 17,978 translated, 6,715 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical names and markup; no Swedish prose words with three identical consecutive letters.

## Class reference batch 405 — 2026-12-05

Translated 12 LabelSettings and Label3D entries for camera distance, alignment, stacked outlines/shadows, and spacing. Uploaded the full PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 17,990 translated, 6,703 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers only; no Swedish prose words with three identical consecutive letters.

## Class reference batch 406 — 2026-12-05

Translated 12 Light2D/3D shadow and light properties. Uploaded the complete PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,002 translated, 6,691 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 407 — 2026-12-05

Translated 12 Light3D baking and LightmapGI entries. Uploaded the whole PO file and verified with a fresh full download. Weblate accepted 12 entries; verified counts: 18,014 translated, 6,679 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 408 — 2026-12-05

Translated 12 LightmapGI shadowmask, supersampling, texel-density, and bake-error entries. Downloaded the full PO to the workspace, uploaded the complete file, then verified with a second full download. Weblate accepted 12 entries; verified counts: 18,026 translated, 6,667 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters. /tmp hit the user disk quota, so the complete working files were kept in the workspace.

## Class reference batch 409 — 2026-12-05

Translated 12 LightmapGI atlas/shadowmask, LightmapperRD, LightmapProbe, and bone rotation modifier entries. Uploaded the complete PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,038 translated, 6,655 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 410 — 2026-12-05

Translated 12 bone rotation modifier and Line2D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,050 translated, 6,643 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 411 — 2026-12-05

Translated 12 Line2D properties for caps, closure, color, gradients, joints, points, and texture style. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,062 translated, 6,631 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 412 — 2026-12-05

Translated 12 Line2D joint, cap, and texture modes and a Line3D orientation entry. Uploaded the complete PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,074 translated, 6,619 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 413 — 2026-12-05

Translated 12 Line3D material/UV and LineEdit input descriptions, including keyboard shortcuts and preserved GDScript/C# examples. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,086 translated, 6,607 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers and preserved code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 414 — 2026-12-05

Translated 12 LineEdit grapheme, IME, caret, and display properties. Uploaded the complete PO file and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,098 translated, 6,595 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/emoji codepoints; no Swedish prose words with three identical consecutive letters.

## Class reference batch 415 — 2026-12-05

Translated 12 LineEdit icon sizing, submit behavior, maximum length, virtual keyboard, signals, emoji picker, and icon display entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,110 translated, 6,583 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical code examples; no Swedish prose words with three identical consecutive letters.

## Class reference batch 416 — 2026-12-05

Translated 12 LineEdit audio, focus-style, and LinkButton entries, preserving linked URI and code examples. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,122 translated, 6,571 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 errors/warnings (one informational start-boundary note for a translated link label); svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical code examples; no Swedish prose words with three identical consecutive letters.

## Class reference batch 417 — 2026-12-05

Translated 12 LinkButton theme, Logger callbacks, log message types, and LookAtModifier3D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,134 translated, 6,559 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 errors/warnings (one informational start-boundary note for a translated class link); svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 418 — 2026-12-05

Translated 12 LookAtModifier3D descriptions for targeting, interpolation, angle limits, bone selection, and forward-axis origin. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,146 translated, 6,547 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 419 — 2026-12-05

Translated 12 LookAtModifier3D origin, interpolation, and primary/secondary angle limitation entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,158 translated, 6,535 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 420 — 2026-12-05

Translated 12 LookAtModifier3D secondary-angle, symmetry, transition, and rotation limitation entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,170 translated, 6,523 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 errors/warnings (one informational start-boundary note for a translated class link); svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 421 — 2026-12-05

Translated 12 origin, MainLoop, application notification, and MarginContainer entries. Preserved the GDScript and C# MainLoop examples. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,182 translated, 6,511 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 422 — 2026-12-05

Translated 12 MarginContainer, position marker, and Material entries. Preserved the GDScript/C# examples. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,194 translated, 6,499 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 423 — 2026-12-05

Translated 12 Material and MenuBar descriptions, including render priority and right-to-left menu styles. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,206 translated, 6,487 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 424 — 2026-12-05

Translated 12 PopupMenu check states and Mesh surface entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,218 translated, 6,475 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 425 — 2026-12-05

Translated 12 Mesh surface arrays, materials, custom channels, index data, and storage-buffer flags. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,230 translated, 6,463 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 426 — 2026-12-05

Translated 12 convex mesh decomposition parameters. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,242 translated, 6,451 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical terminology; no Swedish prose words with three identical consecutive letters.

## Class reference batch 427 — 2026-12-05

Translated 12 convex clipping, MeshDataTool, and MeshInstance2D entries. Preserved GDScript/C# examples and links. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,254 translated, 6,439 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 428 — 2026-12-05

Translated 12 MeshInstance3D, skinning, surface material override, GridMap, and shadow-casting entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,266 translated, 6,427 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 429 — 2026-12-05

Translated 12 GridMap item data and MethodTweener/editor entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,278 translated, 6,415 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 430 — 2026-12-05

Translated 12 missing-node/resource editor entries and native mobile VR/VRS descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,290 translated, 6,403 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 431 — 2026-12-05

Translated 12 ModifierBoneTarget3D, MovieWriter, MultiMesh, and related entries. Preserved URLs and code examples. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,302 translated, 6,391 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters (URL/code tokens excluded).

## Class reference batch 432 — 2026-12-05

Translated 12 MultiMesh data, interpolation, and multiplayer RPC entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,314 translated, 6,379 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 433 — 2026-12-05

Translated 12 MultiplayerAPIExtension, MultiplayerPeer, and MultiplayerSpawner entries. Preserved all sample code and API identifiers. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,326 translated, 6,367 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 434 — 2026-12-05

Translated 12 MultiplayerSynchronizer visibility, replication, and state signal entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,338 translated, 6,355 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 435 — 2026-12-05

Translated 12 process/physics visibility, synchronization mutex, and NativeMenu entries. Preserved the native menu code example. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,350 translated, 6,343 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers/example code; no Swedish prose words with three identical consecutive letters.

## Class reference batch 436 — 2026-12-05

Translated 12 NativeMenu item, submenu, and callback methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,362 translated, 6,331 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 437 — 2026-12-05

Translated 12 NativeMenu count, item, submenu, callback, and system-menu methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,374 translated, 6,319 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang writing rules pass; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 438 — 2026-12-05

Translated 12 NativeMenu system-menu and item state methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,386 translated, 6,307 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang reviewed (one expected API parameter term `feature`); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 439 — 2026-12-05

Translated 12 NativeMenu global menu, callback, item state, and multistate entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,398 translated, 6,295 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 440 — 2026-12-05

Translated 12 NativeMenu radio, multistate, submenu, metadata, callback, and capability entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,410 translated, 6,283 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 441 — 2026-12-05

Translated 12 NativeMenu capability/system menu and NavigationAgent2D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,422 translated, 6,271 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 errors or warnings (two informational quotation boundary notices); svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 442 — 2026-12-05

Translated 12 NavigationAgent2D path, target, avoidance layer, and velocity entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,434 translated, 6,259 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 443 — 2026-12-05

Translated 12 NavigationAgent properties for avoidance priority, navigation layers, path limits, simplification, and target distance. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,446 translated, 6,247 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed (corrected vägpunkter/vägpunkten); no Swedish prose words with three identical consecutive letters.

## Class reference batch 444 — 2026-12-05

Translated 12 NavigationAgent2D/3D velocity, signal, and avoidance entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,458 translated, 6,235 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 445 — 2026-12-05

Translated 12 NavigationAgent3D avoidance settings and NavigationLink2D/3D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,470 translated, 6,223 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 446 — 2026-12-05

Translated 12 NavigationLink and NavigationMesh baking entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,482 translated, 6,211 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 447 — 2026-12-05

Translated 12 NavigationMeshGenerator and NavigationMeshSourceGeometryData3D entries, including baking and threading guidance. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,494 translated, 6,199 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 448 — 2026-12-05

Translated 12 NavigationMeshSourceGeometryData entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,506 translated, 6,187 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10, with two punctuation notices inside preserved GDScript code; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 449 — 2026-12-05

Translated 12 NavigationMeshSourceGeometryData3D and NavigationObstacle2D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,518 translated, 6,175 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10 with punctuation notices inside preserved GDScript code; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 450 — 2026-12-05

Translated 12 NavigationObstacle2D/3D methods, properties, and descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,530 translated, 6,163 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 451 — 2026-12-05

Translated 12 NavigationObstacle3D and NavigationPathQueryParameters2D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,542 translated, 6,151 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 452 — 2026-12-05

Translated 12 NavigationPathQueryParameters/Result and NavigationPolygon entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,554 translated, 6,139 empty, 2 fuzzy of 24,695. Code blocks were compared verbatim with the source.

Validation: l10n-lint 0 issues; svlang 10/10 (code identifiers excluded); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 453 — 2026-12-05

Translated 12 NavigationPolygon and navigation baking entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,566 translated, 6,127 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 454 — 2026-12-05

Translated 12 navigation baking settings and NavigationRegion2D entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,578 translated, 6,115 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 455 — 2026-12-05

Translated 12 NavigationRegion2D/3D methods, signals, and descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,590 translated, 6,103 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 456 — 2026-12-05

Translated 12 NavigationServer2D overview and agent avoidance entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,602 translated, 6,091 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 457 — 2026-12-05

Translated 12 NavigationServer2D agent avoidance and navigation baking entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,614 translated, 6,079 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 458 — 2026-12-05

Translated 12 NavigationServer link query and property entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,626 translated, 6,067 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 459 — 2026-12-05

Translated 12 NavigationServer link and map query entries, including forced synchronization guidance. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,638 translated, 6,055 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 460 — 2026-12-05

Translated 12 navigation map synchronization and NavigationServer obstacle entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,650 translated, 6,043 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 461 — 2026-12-05

Translated 12 NavigationServer obstacle and source geometry/query entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,662 translated, 6,031 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 462 — 2026-12-05

Translated 12 navigation region, path simplification, source geometry parser, and server manager entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,674 translated, 6,019 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 463 — 2026-12-05

Translated 12 NavigationServer2D/3D registration, avoidance, and baking entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,686 translated, 6,007 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 464 — 2026-12-05

Translated 12 navigation map cell, surface query, and obstacle entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,698 translated, 5,995 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 465 — 2026-12-05

Translated 12 NavigationServer3D path query, source parser, and region entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,710 translated, 5,983 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 466 — 2026-12-05

Translated 12 NinePatchRect and Node documentation entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,722 translated, 5,971 empty, 2 fuzzy of 24,695. Embedded code example preserved verbatim.

Validation: l10n-lint 0 errors or warnings (one informational boundary notice); svlang 10/10; msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 467 — 2026-12-05

Translated 12 Node processing, input, child, grouping, and translation entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,734 translated, 5,959 empty, 2 fuzzy of 24,695. Embedded code blocks preserved verbatim.

Validation: l10n-lint 0 errors or warnings; svlang 10/10 (notices were in preserved code and URL paths); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 468 — 2026-12-05

Translated 12 Node auto-translation, process-mode, Tween, duplication, search, accessibility, and child/group query entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,746 translated, 5,947 empty, 2 fuzzy of 24,695. Three embedded code blocks were verified verbatim.

Validation: l10n-lint 0 issues; svlang 10/10 (spacing notices were in preserved code); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 469 — 2026-12-05

Translated 12 Node ordering, path, child, parent, and timing entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,758 translated, 5,935 empty, 2 fuzzy of 24,695. Embedded code and tree examples preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10 (spacing notices were in preserved examples); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 470 — 2026-12-05

Translated 12 Node tree and editor state query entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,770 translated, 5,923 empty, 2 fuzzy of 24,695. Both tree text examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10 (notices were in preserved examples); msgfmt passes; Hunspell-sv reviewed, with technical identifiers; no Swedish prose words with three identical consecutive letters.

## Class reference batch 471 — 2026-12-05

Translated 12 Node state, physics interpolation, child ordering, tree printing, and recursive notification entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,782 translated, 5,911 empty, 2 fuzzy of 24,695. Both embedded tree text examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10 (spacing notices in preserved tree example excluded from Swedish prose check); msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 472 — 2026-12-05

Translated 12 Node accessibility, deletion queue, parent/group, ready, physics interpolation, and RPC entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,794 translated, 5,899 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 8.3/10 (long API descriptions flagged for length); msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 473 — 2026-12-05

Translated 12 Node editor folding, editability, multiplayer authority, physics and input processing, and instance placeholder entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,806 translated, 5,887 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 474 — 2026-12-05

Translated 12 Node thread-safe property, translation domain, warning, auto-translation, description, multiplayer, name/owner, interpolation, and processing properties. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,818 translated, 5,875 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 475 — 2026-12-05

Translated 12 Node thread group, process ordering, scene path, unique owner access, and child/editor signals. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,830 translated, 5,863 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 476 — 2026-12-05

Translated 12 Node replacement, tree exit, and processing notifications. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,842 translated, 5,851 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 477 — 2026-12-05

Translated 12 Node instantiation, processing, physics, mouse, window focus, and Android back request notifications. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,854 translated, 5,839 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 478 — 2026-12-05

Translated 12 Window, Viewport, memory, translation, crash, text server, and accessibility notifications. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,866 translated, 5,827 empty, 2 fuzzy of 24,695. The embedded code sample was preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 479 — 2026-12-05

Translated 12 Node accessibility, process mode, and threaded processing descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,878 translated, 5,815 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 480 — 2026-12-05

Translated 12 Node physics interpolation, duplication flags, internal placement, and automatic translation descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,890 translated, 5,803 empty, 2 fuzzy of 24,695. The embedded code sample was preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 481 — 2026-12-05

Translated 12 Node auto-translation and Node2D descriptions and methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,902 translated, 5,791 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 482 — 2026-12-05

Translated 12 Node2D and Node3D coordinate, rotation, scale, skew, and base class descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,914 translated, 5,779 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 483 — 2026-12-05

Translated 12 Node3D gizmo, transform, world, rotation, scale, translation, and visibility descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,926 translated, 5,767 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 484 — 2026-12-05

Translated 12 Node3D transform notifications, visibility, look-at, orthonormalization, and rotation methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,938 translated, 5,755 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 485 — 2026-12-05

Translated 12 Node3D scaling, orthonormalization, transform notifications, gizmo selection, visibility, coordinate conversion, and translation descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,950 translated, 5,743 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 486 — 2026-12-05

Translated 12 Node3D gizmo, basis, position, rotation, transform, and inspector display descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,962 translated, 5,731 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 487 — 2026-12-05

Translated 12 Node3D rotation order, scale, transform inheritance, visibility range, and transform notifications. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,974 translated, 5,719 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 488 — 2026-12-05

Translated 12 quaternion/basis rotation, Node3DGizmo, NodePath, and 2D RPG demo entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,986 translated, 5,707 empty, 2 fuzzy of 24,695. All embedded code examples were preserved verbatim.

Validation: l10n-lint 0 errors or warnings (one informational boundary notice); svlang 9.1/10 (long NodePath description flagged for length); msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 489 — 2026-12-05

Translated 12 NodePath and noise generation descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 18,998 translated, 5,695 empty, 2 fuzzy of 24,695. GDScript and C# examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 490 — 2026-12-05

Translated 12 Noise and NoiseTexture2D/3D descriptions, properties, and generation behavior. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,010 translated, 5,683 empty, 2 fuzzy of 24,695. Both embedded code examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 491 — 2026-12-05

Translated 12 Noise and Object descriptions, property overrides, initialization, iterator, notification, and property revert methods. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,022 translated, 5,671 empty, 2 fuzzy of 24,695. All embedded GDScript and C# examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 9.2/10 (the word-length/term scan also sees preserved technical names and URL text); msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 492 — 2026-12-05

Translated 12 Object property setting, string representation, property validation, user signal, deferred calls, connection, memory, property retrieval, and instance ID entries. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,034 translated, 5,659 empty, 2 fuzzy of 24,695. All embedded GDScript and C# examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 493 — 2026-12-05

Translated 12 Object metadata, method, property, signal, and translation domain descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,046 translated, 5,647 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 494 — 2026-12-05

Translated 12 Object queue, metadata, signal, property, translation, and lifecycle descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,058 translated, 5,635 empty, 2 fuzzy of 24,695. GDScript and C# examples were preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 495 — 2026-12-05

Translated 12 deferred/persistent signal connection, occlusion culling, light attenuation, and OpenXR binding descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,070 translated, 5,623 empty, 2 fuzzy of 24,695. Embedded code was preserved verbatim.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 496 — 2026-12-05

Translated 12 OpenXR analog threshold, haptic, spatial anchor, and thread settings descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,082 translated, 5,611 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 497 — 2026-12-05

Translated 12 OpenXR runtime thread hints, GDExtension API descriptions, and OpenXR API type labels. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,094 translated, 5,599 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 498 — 2026-12-05

Translated 12 OpenXR debug labels, action/hand handles, API helper, play space, render state, and camera frustum descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,106 translated, 5,587 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 499 — 2026-12-05

Translated 12 OpenXR view, debug label, blend mode, session, and swapchain descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,118 translated, 5,575 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 500 — 2026-12-05

Translated 12 OpenXR composition layer, frame info, reference space, debug naming, render target, pose, and unregister descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,130 translated, 5,563 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 501 — 2026-12-05

Translated 12 OpenXR extension unregister, resolution, result, blend mode, and binding modifier descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,142 translated, 5,551 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 502 — 2026-12-05

Translated 12 OpenXR binding modifier editor and composition layer descriptions, Android surface access, ray intersection, alpha blending, and hole punching. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,154 translated, 5,539 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 503 — 2026-12-05

Translated 12 OpenXR composition layer and swapchain state properties, including protected content, alpha, color channel swizzle, wrap mode, and filtering. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,166 translated, 5,527 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 504 — 2026-12-05

Translated 12 OpenXR swapchain mipmap, channel swizzle, wrap, Android surface, and texture filtering descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,178 translated, 5,515 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 505 — 2026-12-05

Translated 12 OpenXR texture wrap and color-channel mappings and composition layer eye visibility labels. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,190 translated, 5,503 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 506 — 2026-12-05

Translated 12 OpenXR composition layer cylinder, sphere, and quad descriptions and geometry properties. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,202 translated, 5,491 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 507 — 2026-12-05

Translated 12 OpenXR quad sizing, DPad binding modifier, extension wrapper threading, and camera view offset descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,214 translated, 5,479 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 508 — 2026-12-05

Translated 12 OpenXR extension wrapper view projection, composition layer, extension property, and lifecycle descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,226 translated, 5,467 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 509 — 2026-12-05

Translated 12 OpenXR viewport rendering hooks, controller metadata, and session lifecycle descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,238 translated, 5,455 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

## Class reference batch 510 — 2026-12-05

Translated 12 OpenXR session state, composition layer lifecycle, view configuration, extension frame data, and initialization descriptions. Uploaded the complete PO and verified with a second full download. Weblate accepted 12 entries; verified counts: 19,250 translated, 5,443 empty, 2 fuzzy of 24,695.

Validation: l10n-lint 0 issues; svlang 10/10; msgfmt passes; Hunspell-sv found no spelling errors in prose; no Swedish prose words with three identical consecutive letters.

### Batch 511 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 12 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,262 translated, 5,431 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10 (unusual technical tokens reviewed as identifiers); Hunspell produced only identifiers/technical terms; triple-identical-letter scan clean.

### Batch 512 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,312 translated, 5,381 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10 (technical identifiers reviewed); Hunspell false positives were technical/API identifiers and embedded code; triple-identical-letter scan clean.

### Batch 513 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,362 translated, 5,331 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10 (unusual technical terminology and identifiers reviewed); Hunspell false positives reviewed as API identifiers/technical vocabulary; triple-identical-letter scan clean.

### Batch 514 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,412 translated, 5,281 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell reviewed, with technical terminology identified among reported terms; triple-identical-letter scan clean.

### Batch 515 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,462 translated, 5,231 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10 (two `trigger` flags are literal OpenXR binding paths and were preserved); Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 516 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,512 translated, 5,181 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 9.2/10 (technical identifiers and the standard Swedish verb “identifiera” reviewed); Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 517 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,562 translated, 5,131 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 9.2/10 (technical identifiers and the standard Swedish verb “identifiera” reviewed); Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 518 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,612 translated, 5,081 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 9.2/10 (technical identifiers and the standard Swedish verb “identifiera” reviewed); Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 519 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,662 translated, 5,031 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell reviewed, including a genitive correction; triple-identical-letter scan clean.

### Batch 520 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,712 translated, 4,981 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10 (code and API names in examples were retained); Hunspell technical identifiers/code reviewed; triple-identical-letter scan clean.

### Batch 521 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted (repeat submission reported 0 new entries).
- Re-downloaded the complete PO for verification: 24,695 total, 19,762 translated, 4,931 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 9.2/10 (technical identifiers and inline API names preserved); Hunspell technical identifiers/code reviewed; triple-identical-letter scan clean.

### Batch 522 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,812 translated, 4,881 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 523 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,862 translated, 4,831 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell output consisted of API identifiers; triple-identical-letter scan clean.

### Batch 524 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,912 translated, 4,781 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell output consisted of API identifiers; triple-identical-letter scan clean.

### Batch 525 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 19,962 translated, 4,731 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 6.0/10 (lower score is driven by API identifiers and dense shape-data lists); Hunspell technical identifiers reviewed; triple-identical-letter scan clean.

### Batch 526 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 strings were imported. Two strings were corrected in a follow-up upload using `conflicts=replace-translated` after lint caught missing newlines in their first import.
- Re-downloaded the complete PO for verification: 24,695 total, 20,012 translated, 4,681 empty, 2 fuzzy.
- Checks: corrected batch l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell output consisted of API identifiers; triple-identical-letter scan clean.

### Batch 527 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,062 translated, 4,631 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang 10.0/10; Hunspell output consisted of API identifiers; triple-identical-letter scan clean.

### Batch 528 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,112 translated, 4,581 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang flagged technical identifiers and one long but information-dense API list; Hunspell output was reviewed and primarily contained technical terms/identifiers; triple-identical-letter scan clean.

### Batch 529 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,162 translated, 4,531 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; svlang/Hunspell flagged Godot API identifiers and technical terminology for manual review; triple-identical-letter scan clean.

### Batch 530 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,212 translated, 4,481 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean.

### Batch 531 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,262 translated, 4,431 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean.

### Batch 532 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,312 translated, 4,381 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean.

### Batch 533 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,362 translated, 4,331 empty, 2 fuzzy.
- Checks: `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean. l10n-lint reported one URL-preservation warning on the unchanged Blurbusters URL markup in the FPS setting (no errors); svlang and Hunspell outputs were reviewed for technical identifiers and terms.

### Batch 534 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,412 translated, 4,281 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean.

### Batch 535 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,462 translated, 4,231 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 536 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,512 translated, 4,181 empty, 2 fuzzy.
- Checks: l10n-lint had no errors or warnings (one informational mixed-quote notice); `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 537 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,562 translated, 4,131 empty, 2 fuzzy.
- Checks: `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean. l10n-lint had no errors and one URL-preservation warning on the unchanged W3C link with translated anchor text; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 538 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,612 translated, 4,081 empty, 2 fuzzy.
- Checks: `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean. l10n-lint had no errors and one URL-preservation warning on the unchanged Mozilla CA bundle URL with translated anchor text; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 539 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,662 translated, 4,031 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 540 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,712 translated, 3,981 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup tags matched; triple-identical-letter scan clean; svlang/Hunspell output manually reviewed for technical identifiers and terms.

### Batch 541 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,762 translated, 3,931 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean on the changed batch and full file; protected markup/code/API references and line breaks manually checked; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed for technical identifiers and terms.

### Batch 542 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted. One terminology refinement was then accepted with `replace-translated`.
- Re-downloaded the complete PO for verification: 24,695 total, 20,812 translated, 3,881 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; three warnings were checked manually (two URL-anchor parser false positives and one false duplicate on the `[code]` markup). `msgfmt --check` clean; markup, API references, code blocks, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed for technical identifiers and terms. Project terminology was checked against Godot's terminology list.

### Batch 543 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,862 translated, 3,831 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; three URL-anchor parser warnings were checked manually and URL targets match source. `msgfmt --check` clean; markup, identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed. Terminology checked against the Godot glossary.

### Batch 544 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,912 translated, 3,781 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, API identifiers, code blocks, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed for technical terms.

### Batch 545 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 20,962 translated, 3,731 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; two URL-anchor parser warnings were checked manually and URL targets match source. `msgfmt --check` clean; markup, identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 546 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,012 translated, 3,681 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, API identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 547 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,062 translated, 3,631 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; one link-anchor parser warning was checked manually and the URL target matches source. `msgfmt --check` clean; protected markup, code fragments and examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 548 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,112 translated, 3,581 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; one repeated-token warning was in the unchanged TLAS code example. `msgfmt --check` clean; protected markup, API identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 549 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,162 translated, 3,531 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, API identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 550 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,212 translated, 3,481 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, API identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 551 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,262 translated, 3,431 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; one URL-anchor parser warning was checked manually and the URL target matches source. `msgfmt --check` clean; protected markup, API identifiers, code examples, URL targets, and newlines verified; no triple-identical-letter words in Swedish prose. svlang found no writing-rule issues; Hunspell output manually reviewed.

### Batch 552 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,312 translated, 3,381 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; `msgfmt --check` clean; protected markup, API identifiers, code examples and newlines verified; no triple-identical-letter words in Swedish prose. svlang and Hunspell outputs manually reviewed for writing-rule issues and technical vocabulary.

### Batch 553 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,362 translated, 3,331 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; markup, API identifiers, code examples and source newlines verified; no triple-identical-letter words in Swedish prose. svlang and Hunspell findings were manually reviewed; remaining flags are API identifiers, platform names or specialized rendering terms.

### Batch 554 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,412 translated, 3,281 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; one URL-anchor parser warning was manually confirmed to preserve the Wikipedia destination. `msgfmt --check` clean; markup, identifiers, examples, variables and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed; remaining flags are technical terms, API/code identifiers or platform constants.

### Batch 555 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,462 translated, 3,231 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; numeric notices were checked against spelled-out quantities and powers of two. `msgfmt --check` clean; markup, identifiers, examples, variables and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed; remaining flags are Godot terms, API/code identifiers or specialized rendering vocabulary.

### Batch 556 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,512 translated, 3,181 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; one number-range warning referred to the preserved code value `[code]0-1[/code]`. `msgfmt --check` clean; protected markup, identifiers, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed; remaining flags are Godot terms, identifiers or specialized rendering vocabulary.

### Batch 557 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,562 translated, 3,131 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, API names, constants, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed; remaining flags are engine terms, identifiers or specialized rendering vocabulary.

### Batch 558 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,612 translated, 3,081 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; dimension notices were checked against 2D/3D/4D type descriptions. `msgfmt --check` clean; protected markup, shader code, API names, constants, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed.
- Added reviewed rendering terms to `TERMINOLOGY.md` for consistent use in the remaining batches.

### Batch 559 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,662 translated, 3,031 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; dimension notices for 2D/3D transform types were reviewed. `msgfmt --check` clean; protected markup, shader types, identifiers, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed.

### Batch 560 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,712 translated, 2,981 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, code samples, identifiers, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed; a svlang punctuation alert was caused by markup tokenization (`[code]true[/code]`) and not Swedish punctuation.

### Batch 561 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,762 translated, 2,931 empty, 2 fuzzy.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, URLs, GDScript/CSV examples, identifiers, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang's long-sentence notice referred to an unchanged CSV example row; Hunspell findings were manually reviewed, including example text in several languages and technical terms.
- Added reviewed bitmap-font and font-hinting terms to `TERMINOLOGY.md`.

### Batch 562 — 2026-12-05
- Reviewed and uploaded the full PO via Weblate API; 50 new strings accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,812 translated, 2,881 empty, 2 fuzzy.
- Checks: l10n-lint had no errors; its number-range notice referred to unchanged numeric ranges in code, and 3D numeric notices were checked against “tredimensionell”. `msgfmt --check` clean; protected markup, URLs, code samples, identifiers, numeric values and source newlines verified; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell findings were manually reviewed.
- Added reviewed font metrics, glyph, texel, VRAM and tangent terms to `TERMINOLOGY.md`.

### Batch 563 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,862 translated, 2,831 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; protected markup, URLs, code samples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or API paths.

### Batch 564 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,912 translated, 2,781 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported no errors; its sole URL warning was a parser false positive on the preserved `[url=...]` tag. `msgfmt --check` passed; markup, URLs, code samples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 565 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 21,962 translated, 2,731 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported 0 errors and 0 warnings (one informational API-boundary notice); `msgfmt --check` passed; markup, URLs, code samples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or code examples.

### Batch 566 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,012 translated, 2,681 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 567 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,062 translated, 2,631 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 568 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,112 translated, 2,581 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 569 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,162 translated, 2,531 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported 0 errors; its sole URL warning was a parser false positive on the preserved iOS documentation URL tag. `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 570 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,212 translated, 2,481 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported 0 errors and 0 warnings; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 571 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,262 translated, 2,431 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 572 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,312 translated, 2,381 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 573 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,362 translated, 2,331 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 574 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,412 translated, 2,281 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 575 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,462 translated, 2,231 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported 0 errors; its percent-spacing warning was a false positive on literal format-string examples that must remain unchanged. `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 576 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,512 translated, 2,181 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 577 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,562 translated, 2,131 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint clean; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 578 — 2026-12-05
- Reviewed and uploaded the complete PO via Weblate API; 50 new strings were accepted.
- Re-downloaded the complete PO for verification: 24,695 total, 22,612 translated, 2,081 empty, 2 fuzzy. All 50 batch entries were populated and exactly 50 entries changed from the verified baseline.
- Checks: l10n-lint reported 0 errors and 0 warnings; `msgfmt --check` clean; BBCode tags, URLs, literal code examples, identifiers, numeric values and source newlines were preserved; no triple-identical-letter sequences in Swedish prose. svlang and Hunspell-sv were run and manually reviewed; remaining flags were technical terms, identifiers or markup.

### Batch 579 — 2026-12-05
- Translated the next 50 empty Class Reference entries (animation loop modes, physics bodies, status indicators, texture streaming, stream peers, and socket states).
- Uploaded the complete PO through the Weblate API; 50 new strings were accepted. Re-downloaded the full catalog and verified exactly 50 changed entries.
- Current component totals: 24,695 entries, 22,664 translated, 2,031 empty, 2 fuzzy.
- `msgfmt --check` passes. `l10n-lint` on the correctly isolated 50-entry batch reports no issues. `msgfmt --check` passes on the full candidate. `svlang` returned 10/10 naturalness; punctuation flags stem from BBCode/API markup stripping. Hunspell signals are technical/API terms. Manually corrected an initial non-Swedish typo. No triple-identical Swedish letters found.

### Batch 580 — 2026-12-05
- Added 20 reviewed Class Reference translations for UNIX domain sockets and String methods.
- Uploaded the complete PO through Weblate API; 20 entries were accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,684 translated, 2,011 empty, 2 fuzzy.
- The isolated batch passes `msgfmt --check` on the full candidate and `l10n-lint` with 0 errors; one URL warning is a URL-label wording detection on a translated label, while the URL itself is retained. Code examples and markup were checked. Hunspell and svlang flags are technical terms/code and BBCode punctuation; no Swedish triple-identical letter sequence found.

### Batch 581 — 2026-12-05
- Added 20 reviewed Class Reference translations for String identifier validation, joining, comparisons, numeric formatting, and split/replace methods.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,704 translated, 1,991 empty, 2 fuzzy.
- `msgfmt --check` passes. `l10n-lint` reports 0 errors; its sole warning is a URL-label heuristic for the translated Sørensen-Dice label. Code examples and markup are preserved. svlang punctuation signals stem from API markup/code formatting; Hunspell signals are technical vocabulary and identifiers. No triple-identical Swedish letters found.

### Batch 582 — 2026-12-05
- Added 20 reviewed Class Reference translations for String encoding, number conversion, URL decoding, and StringName behavior.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,724 translated, 1,971 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Tag/code examples were checked; no triple-identical Swedish letters found. svlang punctuation signals stem from API markup/code formatting; Hunspell signals are API terms and identifiers.

### Batch 583 — 2026-12-05
- Added 20 reviewed Class Reference translations for StringName comparison and StyleBox themes, margins, and variants.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,744 translated, 1,951 empty, 2 fuzzy.
- `msgfmt --check` passes and isolated-batch `l10n-lint` reports 0 errors; remaining URL-label/punctuation signals are heuristic matches. Markup and code examples preserved. svlang and Hunspell signals reviewed as markup, identifiers, and technical terminology. No triple-identical Swedish letters found.

### Batch 584 — 2026-12-05
- Added 20 reviewed Class Reference translations about StyleBox texture tiling, SubViewport behavior, and SurfaceTool mesh creation.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,764 translated, 1,931 empty, 2 fuzzy.
- `msgfmt --check` passes and isolated-batch `l10n-lint` reports 0 errors; warnings are translated URL-label and markup heuristics. Code examples and tags verified; no triple-identical Swedish letters found. svlang and Hunspell signals reviewed as markup and 3D-engine vocabulary.

### Batch 585 — 2026-12-05
- Added 20 reviewed Class Reference translations about SurfaceTool geometry and SyntaxHighlighter, SystemFont, and TabBar behavior.
- Applied the Godot glossary preference for `vertex` as `hörnpunkt` in Swedish explanatory prose; retained API names.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,784 translated, 1,911 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. SyntaxHighlighter code samples and markup verified; no triple-identical Swedish letters found. svlang and Hunspell signals are API terms and identifiers reviewed in context.

### Batch 586 — 2026-12-05
- Added 20 reviewed Class Reference translations about TabBar properties, navigation, and signals.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,804 translated, 1,891 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup and code examples verified; no triple-identical Swedish letters found. svlang and Hunspell signals reviewed; remaining items are compounds and markup-related punctuation.

### Batch 587 — 2026-12-05
- Added 20 reviewed Class Reference translations for TabBar sizing, icon colors, and interaction sounds.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,824 translated, 1,871 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang and Hunspell signals reviewed; remaining items are technical compounds and the literal `true` value.

### Batch 588 — 2026-12-05
- Added 20 reviewed Class Reference translations about tab focus and TabContainer behavior.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,844 translated, 1,851 empty, 2 fuzzy.
- `msgfmt --check` passes and isolated-batch `l10n-lint` reports 0 errors; a false-friend heuristic refers to source wording but Swedish target uses “valda”. Markup verified; no triple-identical Swedish letters found. svlang and Hunspell signals reviewed as markup and compounds.

### Batch 589 — 2026-12-05
- Added 20 reviewed Class Reference translations about text editing, multicaret editing, and text-position helpers.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,864 translated, 1,831 empty, 2 fuzzy.
- `msgfmt --check` passes and isolated-batch `l10n-lint` reports 0 errors; a URL-label warning is heuristic because the linked Input Method label is translated. Markup and code examples verified; no triple-identical Swedish letters found. svlang and Hunspell signals reviewed as API terms, code and abbreviations.

### Batch 590 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextEdit menu behavior, composite characters, and caret/selection helpers.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,884 translated, 1,811 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup and code samples verified; no triple-identical Swedish letters found. svlang returned 8.8/10 with noise from embedded code and examples; Hunspell signals are API identifiers and code.

### Batch 591 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextEdit line counts, caret visibility, gutters, selections, and edit operations.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,904 translated, 1,791 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are mostly API names and literal code values.

### Batch 592 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextEdit search, selection, caret movement, and gutter controls.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,924 translated, 1,771 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup and code examples verified; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell signals are API identifiers and literal code values.

### Batch 593 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextEdit caret settings and gutter drawing.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,944 translated, 1,751 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Preserved literal punctuation in custom word-separator characters and checked markup; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are API names/keyboard labels and technical terms.

### Batch 594 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextEdit sound/focus settings and TextLine/TextMesh rendering.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,964 translated, 1,731 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are rendering/API terminology reviewed in context.

### Batch 595 — 2026-12-05
- Added 20 reviewed Class Reference translations about text paragraphs, text drawing, and TextServer font/glyph cache APIs.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 22,984 translated, 1,711 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are rendering/API terminology reviewed in context.

### Batch 596 — 2026-12-05
- Added 20 reviewed Class Reference translations about font glyph outlines, cache settings, and Unicode identifiers.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,004 translated, 1,691 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell signals are graphics, font, API and Unicode terminology reviewed in context.

### Batch 597 — 2026-12-05
- Added 20 reviewed Class Reference translations about Unicode character properties, text buffer runs, and shaped text drawing.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,024 translated, 1,671 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are mainly identifiers, API terms, and preserved code examples.

### Batch 598 — 2026-12-05
- Added 20 reviewed Class Reference translations about text casing, justification, whitespace trimming, and ellipsis behavior.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,044 translated, 1,651 empty, 2 fuzzy.
- `msgfmt --check` passes. Isolated-batch `l10n-lint` reports 0 errors; two duplicate-word warnings are false matches on repeated `[code]...[/code]` markup in examples. Literal flag sequence preserved. svlang returned 10/10; Hunspell flags are technical terms. No triple-identical Swedish letters found.

### Batch 599 — 2026-12-05
- Added 20 reviewed Class Reference translations about grapheme flags, bitmap scaling, TextServer variants, and custom text server interfaces.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,064 translated, 1,631 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup and code samples checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are API terms and preserved code identifiers.

### Batch 600 — 2026-12-05
- Added 20 reviewed Class Reference translations about glyph caches, font rendering parameters, and text server font support.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,084 translated, 1,611 empty, 2 fuzzy.
- `msgfmt --check` passes. Isolated-batch `l10n-lint` reports 0 errors; the percent-spacing warning applies to literal code values `[code]50%[/code]` and `[code]200%[/code]`, which were preserved. svlang returned 10/10; no triple-identical Swedish letters found. Hunspell flags are graphics/font terms.

### Batch 601 — 2026-12-05
- Added 20 reviewed Class Reference translations about text server features, text buffer drawing, and shaping.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,104 translated, 1,591 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are API terminology and technical compounds.

### Batch 602 — 2026-12-05
- Added 20 reviewed Class Reference translations about text server fallback and 2D texture arrays.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,124 translated, 1,571 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass (one informational numeric mismatch on the translated term “tredimensionell”). Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are engine/rendering terminology reviewed in context.

### Batch 603 — 2026-12-05
- Added 20 reviewed Class Reference translations about TextureButton states, RenderingDevice textures, and radial progress texture settings.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,144 translated, 1,551 empty, 2 fuzzy.
- `msgfmt --check` passes. Isolated-batch `l10n-lint` reports 0 errors; one duplicate-word warning is a markup false positive in code values. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are UI/graphics vocabulary.

### Batch 604 — 2026-12-05
- Added 20 reviewed Class Reference translations about NinePatch dimensions, texture controls, and dynamic texture streaming.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,164 translated, 1,531 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are GPU/texture terminology and literal code values.

### Batch 605 — 2026-12-05
- Added 20 reviewed Class Reference translations about themes, sound properties, threads, and tile occlusion.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,184 translated, 1,511 empty, 2 fuzzy.
- `msgfmt --check` passes. Isolated-batch `l10n-lint` reports 0 errors; one informational boundary heuristic is expected for [TileData] at sentence start. Markup checked; no triple-identical Swedish letters found. svlang returned 9.9/10; Hunspell flags are engine terms and API identifiers.

### Batch 606 — 2026-12-05
- Added 20 reviewed Class Reference translations about TileData, TileMap runtime updates, and tile occlusion/navigation.
- Uploaded the complete PO through Weblate API; 20 entries accepted. Re-downloaded the full catalog and verified exactly 20 newly populated entries.
- Current component totals: 24,695 entries, 23,204 translated, 1,491 empty, 2 fuzzy.
- `msgfmt --check` and isolated-batch `l10n-lint` pass. Markup checked; no triple-identical Swedish letters found. svlang returned 10/10; Hunspell flags are tile and navigation identifiers reviewed in context.


## Batch 607 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,471 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, preserved the code sample verbatim, and reviewed Swedish prose with `svlang` and `hunspell-sv`.
- Translation memory/tool warnings were reviewed; remaining dictionary hits are Godot identifiers and technical terminology.


## Batch 608 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,451 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, the code sample was not present in this batch, and reviewed Swedish prose with `svlang` and `hunspell-sv`.
- Dictionary and language-tool flags were reviewed; remaining flags are technical terms, engine names, identifiers, or checker artifacts.


## Batch 609 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,431 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, kept the example code unchanged, and reviewed Swedish prose with `svlang` and `hunspell-sv`.
- Remaining language-tool and dictionary flags were reviewed as technical words, identifiers, or checker artifacts.


## Batch 610 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,411 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, kept literal code unchanged, and reviewed Swedish prose with `svlang` and `hunspell-sv`.
- Reviewed a terminology/capitalization sample from the full catalog. Common `asset` wording is generally translated as `tillgång`; `resurs` is retained for Godot Resource objects.
- Remaining dictionary and language-tool flags are identifiers, proper names, technical compounds, or checker artifacts.

## Terminology and capitalization review — 2026-12-05

- Added the reviewed Godot term `asset` → `tillgång` for game/content assets. Keep `resurs` for Godot `Resource` objects and resource files; use `Tillgångsbutik` for the localized editor tab label `Asset Store`.
- Ran `l10n-lint --checks inconsistent-capitalization` on the complete verified Class Reference catalog (24,695 entries); no capitalization inconsistencies were flagged.


## Batch 611 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,391 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, literal code preservation, and Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags were reviewed as technical terms, identifiers, compounds, or checker artifacts.


## Batch 612 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,371 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` found no errors (one duplicate `PackedScene` notice reflects preserved source code). Checked markup, exact code blocks, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.
- Added the preferred compound `rutidentifierare` to the Godot terminology list.


## Batch 613 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API, then verified the complete downloaded catalog: exactly those 20 entries became translated; total 24,695 entries, 1,351 empty, 2 fuzzy.
- Corrected two earlier tile-identifier strings from `ruttidentifierare` to `rutidentifierare` through Weblate unit API updates; re-downloaded and confirmed both fixes. The backup for batch 611 now reflects these corrections.
- `msgfmt --check` passed; `l10n-lint` found no errors. Its two URL-preservation notices for Unix links were reviewed; link targets and markup are preserved exactly. The one boundary notice is the `[Timer]` class tag at the start of the translated description.
- Markup counts were checked and both code samples are byte-for-byte unchanged. Swedish prose was checked with `svlang` and `hunspell-sv`; no triple repeated letters were found after excluding literal code and markup.


## Batch 614 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,331 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, exact preservation of the TLS code sample, and Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags were reviewed as Godot/API identifiers, technical terms, or checker artifacts.


## Batch 615 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,311 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` found no errors. Its two URL-preservation notices for translated link labels were reviewed; both link targets and markup are preserved. Checked markup tag parity, exact shader preservation, and Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 616 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,291 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` found no errors. Its URL-preservation notice for a translated link label was reviewed; the link target and markup are preserved. Checked markup tag parity, exact code sample preservation, Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 617 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,271 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` found no errors. Its two URL-preservation notices for translated link labels were reviewed; link targets and markup are preserved. Checked markup tag parity, Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 618 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,251 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, exact code sample preservation, Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 619 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,231 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, exact code sample preservation, Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 620 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,211 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 621 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,191 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, exact code sample preservation, Swedish prose with `svlang` and `hunspell-sv`.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 622 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,171 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.


## Batch 623 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,151 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.
- Remaining dictionary and language-tool flags are API identifiers, technical terms, or checker artifacts.

## Batch 624 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,131 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.

## Batch 625 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,111 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked capitalization, markup tag parity, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are reviewed as technical words or checker artifacts.
- Maintained the asset/resource distinction: game assets are “tillgångar”; Godot Resource objects remain “resurser”.

## Batch 626 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,091 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup tag parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`, and found no triple-letter sequences.

## Batch 627 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,071 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with two reviewed warnings (URL inside a BBCode URL tag and duplicated source method across a code sample line break). Preserved all code blocks verbatim.
- Reviewed capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 628 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,051 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` reported no errors (only boundary-character advisories). Code examples were preserved verbatim.
- Reviewed capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 629 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,031 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are reviewed technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 630 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 1,011 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with one reviewed URL-in-BBCode advisory. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 631 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 991 empty, 2 fuzzy.
- `msgfmt --check` passed; `l10n-lint` reported no errors (reviewed URL-label advisories for linked Euclidean-distance illustrations).
- Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 632 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 971 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 633 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 951 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 634 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 931 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical terms/checker artifacts, with no Swedish triple-letter sequence.
- Followed the glossary: imported 3D assets translated as “3D-tillgångar”.

## Batch 635 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 911 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 636 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 891 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 637 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 871 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 638 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 851 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 639 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 831 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with a reviewed BBCode boundary advisory. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 640 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 811 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 641 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 791 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with reviewed URL-label notices for linked MetalFX pages and numeric-range notice on a source code literal. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 642 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 771 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with one reviewed BBCode-boundary advisory. Checked capitalization and Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 643 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 751 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with one reviewed BBCode-boundary advisory. Checked capitalization and Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 644 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 731 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked capitalization and Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical terms/checker artifacts, with no Swedish triple-letter sequence.

## Batch 645 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 711 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with a reviewed BBCode-boundary advisory. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 646 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 691 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 647 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 671 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed with two reviewed BBCode-boundary advisories. Checked capitalization and Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 648 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 651 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 649 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 631 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 650 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 611 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 651 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 591 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 652 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 571 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 653 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 551 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 654 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API.
- Verified by downloading the complete catalog: exactly 20 formerly empty entries became translated; total 24,695 entries, 531 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint` passed. Checked markup/code sample parity, capitalization, Swedish prose with `svlang` and `hunspell-sv`; remaining spell flags are reviewed technical names/checker artifacts, with no Swedish triple-letter sequence.

## Batch 655 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API; Weblate accepted exactly 20 entries.
- Verified by downloading the complete catalog and comparing entries by index: exactly the first 20 formerly empty entries changed; total 24,695 entries, 511 empty, 2 fuzzy.
- `msgfmt --check` passed. `l10n-lint --terminology` reported no errors; its three URL-preservation notices are parser false positives where WebXR occurs inside MDN link labels and the original URLs are preserved exactly. The capitalization rule reported no issues.
- Checked BBCode and code sample parity, capitalization, Swedish prose with `svlang` (10/10) and `hunspell-sv`; remaining spell/frequency flags are technical identifiers/acronyms and reviewed compounds. No Swedish triple-letter sequence.

## Batch 656 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API; Weblate accepted exactly 20 entries.
- Verified by downloading the complete catalog and comparing entries by index: exactly the first 20 formerly empty entries changed; total 24,695 entries, 491 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint --terminology` passed. The capitalization rule reported no issues. Checked BBCode and code sample parity, Swedish prose with `svlang` (10/10) and `hunspell-sv`; remaining spell/frequency flags are API identifiers, technical names and reviewed technical compounds. No Swedish triple-letter sequence.

## Batch 657 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API; Weblate accepted exactly 20 entries.
- Verified by downloading the complete catalog and comparing entries by index: exactly the first 20 formerly empty entries changed; total 24,695 entries, 471 empty, 2 fuzzy.
- `msgfmt --check` and `l10n-lint --terminology` passed. The capitalization rule reported no issues. One URL-preservation warning is a parser false positive for “Input” inside the translated MDN-style link label; the URL target itself is preserved. Checked markup/code parity, Swedish prose with `svlang` (10/10) and `hunspell-sv`; remaining flags are reviewed technical compounds and acronyms. No Swedish triple-letter sequence.

## Batch 658 — 2026-12-05

- Uploaded 20 locally reviewed translations to the Godot Class Reference Swedish catalog using Weblate API; Weblate accepted 20 new entries, and a later terminology correction replaced one existing translation.
- Verified by downloading the complete catalog: total 24,695 entries, 451 empty, 2 fuzzy; all 20 batch strings match the local review file.
- `msgfmt --check` and `l10n-lint --terminology` passed. The capitalization rule reported no issues. Checked markup and code sample parity, Swedish prose with `svlang` (10/10) and `hunspell-sv`; remaining flags are reviewed technical names and compounds. No Swedish triple-letter sequence.

## Status update — 2026-12-06

- Godot Editor (6,583/6,583) and Godot Properties (4,461/4,461) have been term-reviewed and readback-verified; see `editor-review-2026-12-06/STATUS.md`.
- Godot Documentation: 20,576/29,722 translated; 9,146 empty, 0 fuzzy after reviewed batch 003.
- Godot Class Reference: 24,244/24,695 translated; 451 empty, 2 fuzzy after batch 658. Project completion is still in progress.
- Godot glossary TBX is 355/355 with 0 fuzzy. Review found one duplicate uncontextualized `Asset` entry translated as `Resurs`; local correction to `Tillgång` is prepared, but Weblate marks the unit read-only and rejects PATCH (403). See `editor-review-2026-12-06/` for the candidate and server readback.

## Batch 659 — 2026-12-06

- Downloaded the full current Class Reference PO, translated the first 20 empty window behavior strings, and corrected the two remaining fuzzy translations (including a mismatched pose-position description).
- Uploaded the full catalog and verified the complete downloaded file entry by entry: exactly 22 entries changed. Status: 24,264 translated, 431 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. BBCode/API identifiers were checked. `svlang` rated the reviewed text 10/10; Hunspell flags reviewed are platform and API names. No Swedish triple-letter sequence.

## Current component counts — 2026-12-06

- Godot Editor: 6,583/6,583 translated, 0 fuzzy, 0 failing checks.
- Godot Properties: 4,461/4,461 translated, 0 fuzzy, 0 failing checks.
- Godot glossary: 355/355 translated, 0 fuzzy, 0 failing checks; one read-only duplicate `Asset` term still needs a maintainer to change `Resurs` to `Tillgång`.
- Godot Class Reference: 24,264/24,695 translated, 431 empty, 0 fuzzy, 191 failing checks.
- Godot Documentation: 20,576/29,722 translated, 9,146 empty, 0 fuzzy, 1,563 failing checks.

## Batch 660 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty entries (thread pool, 2D/3D worlds, and a 2D world boundary), then uploaded the complete PO and downloaded it again.
- Verified exact entry-by-entry changes: 24,284 translated, 411 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. Code sample and API markup were checked, `svlang` rated the reviewed prose 10/10, and no Swedish letter triplets were found. Hunspell flags were reviewed as Godot terminology, identifiers, and code tokens.

## Batch 661 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty strings (2D/3D world boundary shapes, X.509 certificates, and XML parsing), uploaded the full PO, and downloaded it again.
- Verified exact entry-by-entry changes: 24,304 translated, 391 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check` and capitalization checks passed. `l10n-lint --terminology` reported one URL-preservation warning because its parser treats the closing `]XML[/url]` in the preserved `https://en.wikipedia.org/wiki/XML` link as part of the URL; manual comparison confirmed the target URL is exact. BBCode/API markup and full GDScript/C# code sample were checked. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as identifiers and technical terms. No Swedish letter triplets.

## Batch 662 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty strings (XMLParser methods and XR anchor/body tracking), uploaded the full PO, and downloaded it again.
- Verified exact entry-by-entry changes: 24,324 translated, 371 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. XML markup and API identifiers were preserved. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as identifiers, markup contents and technical terms. No Swedish letter triplets.

## Batch 663 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty strings on XR body tracking and joint data, uploaded the complete PO, and downloaded it again.
- Verified exact entry-by-entry changes: 24,344 translated, 351 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. XR/API markup was preserved, `svlang` rated the reviewed prose 10/10, and no Swedish letter triplets were found. Hunspell flags were reviewed as API terms and specialized skeletal-joint names.

## Current component counts — 2026-12-06 after batches 659–663 and docs 003–007

- Godot Editor: 6,583/6,583 translated, 0 fuzzy, 0 failing checks.
- Godot Properties: 4,461/4,461 translated, 0 fuzzy, 0 failing checks.
- Godot glossary: 355/355 translated, 0 fuzzy, 0 failing checks; one read-only duplicate `Asset` term still needs a maintainer to change `Resurs` to `Tillgång`.
- Godot Class Reference: 24,344 translated, 351 empty, 0 fuzzy of 24,695; 191 failing checks.
- Godot Documentation: 20,656 translated, 9,066 empty, 0 fuzzy of 29,722; 1,563 failing checks.

## Batch 664 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty strings on XR body-tracker joints, uploaded the full PO, and downloaded it again.
- Verified exact entry-by-entry changes: 24,364 translated, 331 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. `svlang` rated the reviewed labels 10/10; Hunspell flags on `mellanhandsled` and `falangled` were reviewed as anatomical technical compounds. No Swedish letter triplets.

## Current component counts — 2026-12-06 after Class Reference batch 664 and Documentation batch 008

- Godot Editor: 6,583/6,583 translated, 0 fuzzy, 0 failing checks.
- Godot Properties: 4,461/4,461 translated, 0 fuzzy, 0 failing checks.
- Godot glossary: 355/355 translated, 0 fuzzy, 0 failing checks; one read-only duplicate `Asset` term still needs a maintainer to change `Resurs` to `Tillgång`.
- Godot Class Reference: 24,364 translated, 331 empty, 0 fuzzy of 24,695; 191 failing checks.
- Godot Documentation: 20,676 translated, 9,046 empty, 0 fuzzy of 29,722; 1,563 failing checks.

## Batch 665 — 2026-12-06

- Downloaded the full current Class Reference catalog, translated and reviewed the next 20 empty finger-joint labels, uploaded the full PO, and downloaded it again.
- Verified exact entry-by-entry changes: 24,384 translated, 311 empty, 0 fuzzy of 24,695; Weblate reports 191 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. `svlang` rated the reviewed labels 10/10; Hunspell flags on `mellanhandsled` and `falangled` were reviewed as anatomical technical compounds. No Swedish letter triplets.
