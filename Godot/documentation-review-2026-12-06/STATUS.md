# Godot documentation review — 2026-12-06

## Batch 001

- Downloaded the full Swedish Godot Documentation catalog, edited locally, and uploaded the full PO using the Weblate API.
- Weblate accepted exactly 20 translations. A subsequent complete download verified an exact 20-entry delta: 29,722 total entries, 9,186 empty, 0 fuzzy.
- `msgfmt --check` and `l10n-lint --terminology` passed. The capitalization rule reported no issues. Exact UI labels were checked against the fully translated Godot Properties catalog; two matching technical descriptions were reused from the Godot Class Reference TM.
- Inline code values and reStructuredText reference targets were verified unchanged. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as Godot terminology, product labels, or code. No Swedish triple-letter sequence.

## Batch 002

- Uploaded 20 locally reviewed translations to the Godot Documentation Swedish catalog; Weblate accepted exactly 20 entries.
- Downloaded the full catalog and verified the exact 20-entry delta: 29,722 total entries, 9,166 empty, 0 fuzzy.
- `msgfmt --check` and `l10n-lint --terminology` passed. The capitalization rule reported no issues. Editor labels were checked against Godot Properties and existing localized dock names; abbreviations and reStructuredText targets were preserved. `svlang` rated the reviewed text 10/10. Hunspell flags were reviewed as standard format/product names and technical terms. No Swedish triple-letter sequence.

## Batch 003

- Downloaded the full current catalog, translated and reviewed 20 consecutive empty entries on WAV audio import options, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 29,722 total, 20,576 translated, 9,146 empty, 0 fuzzy.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization review passed. reStructuredText references, abbreviation markup, and inline code were checked. `svlang` rated the text 10/10; its remaining rare-word flags are Godot/product terms. Hunspell flags were reviewed as format names and technical terminology.
- The `Max Rate` breadcrumb follows the exact Godot Editor TM translation `Maximal takt` and the corrected full documentation catalog was uploaded/read back again. All 20 translations still match exactly.
- Applied project-term refinements before final readback: `Loop mode` follows the Swedish FOSS term bank (`Slinga-läge`), while `Max Rate` follows the exact Godot Editor TM (`Maximal takt`). The revised file was uploaded and verified again.

## Batch 004

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty strings about WAV loops and Ogg Vorbis/MP3 import, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,596 translated, 9,126 empty, 0 fuzzy of 29,722; Weblate reports 1,563 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. reStructuredText links and inline code were checked. Used Godot terminology and exact prior TM matches for `Beat Count` and `Bar Beats`, plus Swedish FOSS term bank entries for `Loop mode` and `Beats Per Minute`. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as identifiers, formats, and technical terms. No Swedish letter triplets.

## Batch 005

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries about audio quality and 3D import formats, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,616 translated, 9,106 empty, 0 fuzzy of 29,722; Weblate reports 1,563 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. reStructuredText targets, links, and inline code were preserved. `svlang` rated the reviewed prose 10/10. Hunspell flags were reviewed as codec, product and API names. No Swedish letter triplets.

## Batch 006

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on glTF export/import and Blender integration, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,636 translated, 9,086 empty, 0 fuzzy of 29,722; Weblate reports 1,563 failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. reStructuredText targets, links, and inline code were checked. Reused the exact Blender UI translation for the glTF deformation-bone setting from the Blender Swedish TM. `svlang` rated the reviewed prose 10/10; Hunspell flags were reviewed as software, formats, and technical terminology. No Swedish letter triplets (URLs excluded).

## Batch 007

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Blender, OBJ, and FBX import workflows, uploaded the complete catalog, and downloaded it again.
- The first readback showed one new Weblate check failure. The unit check pinpointed lost italic markup around “all”; restored the emphasis and re-uploaded the full file. The corrected unit now has no failing check.
- Verified exact entry-by-entry changes: 20,656 translated, 9,066 empty, 0 fuzzy of 29,722; Weblate reports 1,563 failing checks, back to its pre-batch count.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. reStructuredText targets, URL and inline code were checked. Used exact Godot UI terms for `Vertex Color > Use as Albedo` and Blender translation memory for its deformation-bone setting. `svlang` rated the text 10/10; Hunspell flags were reviewed as software and format names. No Swedish letter triplets.

## Batch 008

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on 3D asset orientation, materials, suffixes, and import conventions, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,676 translated, 9,046 empty, 0 fuzzy of 29,722; Weblate reports 1,563 failing checks, unchanged.
- All uses of “asset” in this batch are translated as “tillgång”. `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. reStructuredText targets, links, inline code, suffix identifiers and Blender UI labels were checked. `svlang` rated the reviewed prose 10/10; Hunspell flags were reviewed as software, formats, and identifiers. No Swedish letter triplets.

## Batch 009

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on 3D collision imports, Blender empty-object draw types, occluders, vehicle/rigid suffixes, animation loops, and material alpha, then uploaded the complete catalog and downloaded it again.
- Verified exact entry-by-entry changes: 20,696 translated, 9,026 empty, 0 fuzzy of 29,722. The API accepted 20 entries; readback contained exactly those 20 deltas. Weblate failing-check count was not queried after this batch.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. Preserved reStructuredText class/constant references, markup, suffixes, and Blender menu paths. `svlang` rated the reviewed prose 10/10. Hunspell flags were reviewed as software names, class/API identifiers, and technical compounds. No Swedish letter triplets.

### Batch 009 correction

- Removed added code formatting from the two plain-text headings. Reuploaded and read back the full catalog; Weblate returned to 1,563 failing checks, matching the prior baseline.

## Batch 010

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on vertex color, 3D scene import workflows, root-node settings, tangents, LOD generation, and shadow meshes. Applied the Godot glossary (`mesh` → `nät`, `vertex color` → `hörnfärg`, `Import dock`/`FileSystem dock` → `importdocka`/`filsystemsdocka`) and corrected six terminology inconsistencies from batch 009.
- Uploaded the complete catalog and downloaded it again. The API accepted six terminology corrections and 20 new entries; the readback has the same 29,722 entries and exactly 26 changed translations versus the batch 009 verified baseline. Current status: 20,716 translated, 9,006 empty, 0 fuzzy of 29,722; 1,563 failing checks, unchanged from baseline.
- Two formatting checks were found on readback and corrected: removed added code markup from the `-vcol` heading and restored emphasis in the Import dock caption. Verified those units and all batch 010 units report no failing checks.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. `svlang` rated the reviewed text 10/10. Hunspell flags were reviewed as identifiers, code fragments and technical terms. No Swedish letter triplets.
- Added `root scale`, `import hint`, `LOD level`, and `shadow mesh` to the Godot terminology list.

## Batch 011

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on light baking, skin data, animation import options, and embedded textures for glTF/FBX scenes, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,736 translated, 8,986 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Weblate reports 1,563 failing checks, unchanged.
- Reused exact localized editor terms for `Light Baking`, `Lightmap Texel Size`, `Use Named Skins`, `Trimming`, `Remove Immutable Tracks`, `Path`, and `Allow Geometry Helper Nodes`. `glTF` and `FBX` are preserved as product/file-format identifiers.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. Link targets, inline code, markup, and URLs were checked. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as API identifiers and technical terms. No Swedish letter triplets.

## Batch 012

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Blender glTF import settings: visibility, collections, lights, cameras, custom properties, modifiers, geometry nodes, GPU instances, skins, animation options, and embedded materials. Uploaded the full catalog and downloaded it again.
- Verified exact entry-by-entry changes: 20,756 translated, 8,966 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Weblate reports 1,563 failing checks, unchanged.
- Reused relevant localized Blender UI labels and reviewed each match in context; ignored misleading same-word matches such as `UVs` → “UV-strålning” and “Punctual Lights” → “Punktliga lampor”. `glTF` and `FBX` are preserved as identifiers, which are the only source-equals-target lint notices.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. Link targets, inline code, markup, and URLs were checked. `svlang` rated the reviewed text 10/10; Hunspell flags were reviewed as identifiers and technical terms. No Swedish letter triplets.

## Batch 013

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on post-import scripts, animation-library imports and animation filters, imported scene inheritance, and subresources. Uploaded the full catalog and downloaded it again.
- Verified exact entry-by-entry changes: 20,776 translated, 8,946 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Weblate reports 1,563 failing checks, unchanged.
- Reused exact Godot UI terms for `New`, `Script`, `Path`, `Import Script`, `Reimport`, `Scene`, `Open Scene...`, and `Quick Open Scene...`; all asset mentions are translated as `tillgång`/`tillgångsflöde`.
- `msgfmt --check`, `l10n-lint --terminology`, and capitalization checks passed. Link targets, code, emphasis and URLs were checked. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms. No Swedish letter triplets.

## Batch 014

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on advanced 3D import settings, per-node physics/navigation/occlusion settings, and convex decomposition, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-index changes: 20,796 translated, 8,926 empty, 0 fuzzy of 29,722; 20 changed entries on readback. A Weblate RST check found that translated text inside `:button:` changes the directive markup. Preserved `:button:\`Advanced...\`` exactly from the source; the check cleared. Weblate now reports 1,563 failing checks, matching the prior baseline.
- Reused localized Godot labels for `Advanced...`, `Scene`, `Materials`, `Skip Import`, `Generate`, `Physics`, `Body Type`, `Shape Type`, `Static`, `Dynamic`, `Advanced`, `Precision`, and `Occluder` where those labels were outside fixed RST directives. Used the project glossary for `mesh` → `nät` and `occlusion culling` → `ocklusionseliminering`.
- `msgfmt --check` and default, terminology, and capitalization `l10n-lint` checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API identifiers and technical terms. No Swedish letter triplets.

## Batch 015

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on per-mesh occlusion settings, mesh and material tabs, external Mesh resources, shadow meshes, lightmap UVs, LODs, and external materials. Uploaded the full catalog and downloaded it again.
- Verified exact entry-by-index changes: 20,816 translated, 8,906 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Weblate reports 1,563 failing checks, unchanged.
- Reused exact localized property labels for `Förenklingsavstånd`, `Spara till fil`, `Skapa skuggmesher`, `Ljuskarta‑UV`, `Normal‑sammanslagningsvinkel`, `Använd extern`, and Godot's `Mesher`/`Material` tabs. Preserved `Mesh` class links and external-resource terminology.
- `msgfmt --check` and default, terminology, and capitalization `l10n-lint` checks passed. Link targets, code, emphasis and URLs were checked. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms. No Swedish letter triplets.

## Batch 016

- Downloaded the current full Documentation PO, reviewed 20 consecutive empty entries on material extraction and sharing skeletal animations, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,836 translated, 8,886 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.1%; failing checks remain 1,563, unchanged.
- Reused exact editor labels for `Actions…`, `Extract Materials`, `Use External`, `Materials`, `Save to File`, `Path`, and `Retarget`. Followed established Godot prose for `Bone Rest`, `Bone Pose`, bone poses, `mesh` → `nät`, and asset/resource distinction.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/link checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 017

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on humanoid skeleton profiles and animation retargeting, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,856 translated, 8,866 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.1%; failing checks remain 1,563.
- Applied `tillgång` to a game asset, retained code identifiers, class refs, and `Bone Rest` terminology, and used Godot's established `högerhänt` coordinate-system terminology.
- `msgfmt --check`, default/terminology/capitalization lint, markup checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 018

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on skeleton retargeting, glTF scene export, and project export, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,876 translated, 8,846 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.2%. Fixed a missing repeated inline-code marker on `scale_base_bone`; the affected Weblate unit now passes and failing checks returned to 1,563.
- Reused Godot export UI labels and terms such as `Exportera alla`, `Exportera som...`, `Exportsökväg`, and `Hantera exportmallar...`. Kept the fixed RST editor-menu directive exactly as source.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 019

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on export template management, resource filters, export credentials, CLI export, and platform extensions, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,896 translated, 8,826 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.3%; failing checks remain 1,563.
- Reused the fixed `:button:` directive exactly, kept `:ui:` and `:menu:` directives intact, preserved filenames/flags and code identifiers, and applied the asset → `tillgång` and Resource → `resurs` distinction.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 020

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on platform file extensions, PCK/ZIP resource packs, security, copyright, and packaging, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,916 translated, 8,806 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.3%; failing checks remain 1,563.
- Preserved file extensions, links, code, API names, and the fixed `:menu:` / `:button:` text; followed the established asset → `tillgång` and Resource → `resurs` distinction.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 021

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on patch PCK generation, delta encoding, compression, and loading PCK/ZIP packs, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,936 translated, 8,786 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.4%; failing checks remain 1,563.
- Kept fixed `:Button:` / `:ui:` labels, API identifiers, inline code and class links intact. Security warnings retain their full meaning.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 022

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on resource-pack loading, modding workflows, and OS feature tags, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,956 translated, 8,766 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.5%; failing checks are 1,563.
- Kept Godot API names and links intact. Added the Swedish descriptor `Funktionstaggen` before the literal `visionos` identifier to avoid Weblate treating an unchanged tag value as untranslated; the tag itself remains unchanged and now passes its check.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 023

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on OS feature tags, editor/template builds, precision modes, and CPU architectures, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,976 translated, 8,746 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.5%; failing checks remain 1,563.
- Kept feature-tag identifiers unchanged and added `Funktionstaggen` descriptors so those standalone labels are translated without changing their literal values.
- `msgfmt --check`, default/terminology/capitalization lint, markup checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 024

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on PowerPC/WebAssembly tags, threading flags, and browser host OS tags, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 20,996 translated, 8,726 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.6%; failing checks remain 1,563.
- Kept feature-tag identifiers unchanged and added `Funktionstaggen` descriptors to standalone tag labels. Preserved `\*BSD` escaping.
- `msgfmt --check`, default/terminology/capitalization lint, markup checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 025

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on feature-tag behavior and Windows export architecture, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,016 translated, 8,706 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.7%; failing checks remain 1,563.
- Preserved Godot API names, inline code, exact class-ref targets, and fixed editor menu/button directives. Applied the established `funktionstagg` and export terminology.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 026

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on ARM Windows/Linux exports, PCK embedding, and Windows code signing, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,036 translated, 8,686 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.7%; failing checks are 1,563.
- Corrected a capitalization check by using lowercase `arm` consistently with the source in the ARM32 paragraph. Weblate now reports the affected unit passes. Preserved setting names, environment variables, executables, API references, and URLs.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 027

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Linux architecture guidance, macOS app bundles, bundle IDs, code signing, and notarization, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,056 translated, 8,666 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.8%; failing checks remain 1,563.
- Preserved API references, fixed setting names, terminal commands, permission flags, paths, and URL destinations. `A-Z`/`a-z` ranges are intentionally preserved as literal technical values despite a number-range style hint.
- `msgfmt --check`, default/terminology/capitalization lint, code/reference/URL checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 028

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on macOS `rcodesign` signing/notarization and option descriptions, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,076 translated, 8,646 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.9%; failing checks remain 1,563.
- Preserved signing/notarization commands, option paths, certificate terms, API fields, footnotes, and link URLs. Used the localized editor value `Avaktiverad` for the disabled notarization option.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link/footnote checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 029

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Apple notarization credentials and macOS entitlements for code execution, libraries, microphone, camera, location, contacts, calendar, photos, and Apple events, uploaded the full catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,096 translated, 8,626 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 70.9%; failing checks remain 1,563.
- Preserved API identifiers, entitlement usage-description keys, footnotes, and Apple links. The translation retains each permission's required usage-message guidance.
- `msgfmt --check`, default/terminology/capitalization lint, markup/link/footnote checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 030

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on macOS export variables and Android export prerequisites/setup, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,116 translated, 8,606 empty, 0 fuzzy of 29,722; 20 changed entries on readback. Documentation is 71.0%; failing checks remain 1,563.
- Preserved entitlement usage-message keys, export identifiers, API references, and platform setup caveats. Clarified that the Android editor configures SDKs automatically from Godot 4.8.
- `msgfmt --check`, default/terminology/capitalization lint, code/reference/URL checks, and prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers and technical terms.

## Batch 031

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Android export setup, adaptive/themed icons, AAB signing, and custom Gradle builds; uploaded the complete catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,136 translated, 8,586 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.1%; failing checks remain 1,563.
- Preserved editor setting keys, SDK/CLI names, URLs, code values, and the fixed `:menu:` directive. Added the Swedish menu label outside the literal directive so the translated UI meaning is clear and the RST check passes. Followed the Android UI terminology from Godot's Editor/Properties catalogs.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the reviewed text 10/10. Hunspell flags were reviewed as platform, product, code, and technical compounds.

## Batch 032

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Android keystore options and iOS export/Xcode instructions, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,156 translated, 8,566 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.1%; failing checks remain 1,563.
- Reused the Editor/Properties catalog wording for `Keystore`, `Debug User`, `Debug Password`, `Release User`, `Release Password`, `Identifier`, and `Application`. Preserved class/reference targets, the App Store ID example, code, and the external Xcode controls needed to follow the steps.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10. Hunspell flags were reviewed as Xcode labels, identifiers, product names, and technical compounds.

## Batch 033

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Xcode project membership, iOS export troubleshooting/environment settings, and visionOS export, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,176 translated, 8,546 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.2%; failing checks remain 1,563.
- Applied Godot's `App Role`, `Window`, and provisioning-profile terminology; used `insticksmodul` for iOS plugins. Preserved project/file keys, shell commands, code paths, class-reference targets, URLs, and the visionOS spelling.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10. Hunspell flags were reviewed as Xcode labels, identifiers, product names, and technical compounds.

## Batch 034

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on visionOS immersion and HTML5/Web export, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,196 translated, 8,526 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.3%; failing checks remain 1,563.
- Applied the Godot glossary's `immersive mode` → `uppslukande läge`, retained exact keyboard shortcuts, code identifiers, class refs and links. Adapted Web export terminology and preserved the renderer names and platform casing.
- `msgfmt --check`, terminology/capitalization/default `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `l10n-lint` reports two number-range warnings inside source blog URLs (`godot-4-2` and `in-4-3`); URLs remain unchanged. `svlang` rated the text 10/10. Hunspell flags were reviewed as identifiers, link text, and technical compounds.

## Batch 035

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Web audio playback, export controls, threads/extensions, and Progressive Web Apps, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,216 translated, 8,506 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.3%; failing checks remain 1,563.
- Reused exact Godot setting labels for playback type, stream, thread support, extension support, VRAM compression, resize policy, PWA and offline page. Preserved project-setting suffixes, class refs, service-worker terminology and browser support details. Replaced `HTTP` with `serverhuvuden` after Weblate flagged new acronym capitalization in two entries; both unit checks now pass.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10. Hunspell flags were reviewed as identifiers, service-worker terminology, and technical compounds.

## Batch 036

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty source strings on browser audio policies, web export security/CORS, HTML file serving, compression, and local web-server testing. One source string also occurs in the Web compiling guide, so the complete-file upload updated both occurrences; Weblate accepted 21 units.
- Verified all 21 changed unit records against the readback: 21,237 translated, 8,485 empty, 0 fuzzy of 29,722. Documentation is 71.4%; failing checks remain 1,563.
- Reused Godot's localized `Use Threads`, `Progressive Web App`, and `Enable` settings. Preserved URLs, file names/extensions, code identifiers, class refs and the Shift key markup. Translated repository as `kodförråd` and kept service-worker terminology.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10. Hunspell flags were reviewed as identifiers, service-worker terminology, UI labels, and technical compounds.

## Batch 037

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on local web-server guidance, Chromium/Firefox service-worker troubleshooting, Windows ICO icons and macOS Gatekeeper, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,257 translated, 8,465 empty, 0 fuzzy of 29,722; 20 entries match the verified readback. Documentation is 71.5%; failing checks remain 1,563.
- Preserved service-worker, DevTools and PowerShell control labels where they are literal UI values; reused Godot's localized project-setting labels. Kept all button directives, keyboard shortcuts, command lines, API refs, and code values exact.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, markup/URL/code checks, and Swedish triple-letter scan passed. `svlang` rated the text 10/10. Hunspell flags were reviewed as software names, UI labels, identifiers, and technical compounds.


## Batch 038

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on macOS Gatekeeper and Android Gradle builds, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,277 translated, 8,445 empty, 0 fuzzy of 29,722; 20 changed records match the verified readback. Documentation is 71.6%; failing checks are 1,563.
- Preserved macOS security caveats, commands, RST markup, Android build terminology, API references and links. Fixed a newly introduced inconsistent-reStructuredText check by retaining the source emphasis as `*inte*`.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as software names, identifiers and technical terms.


## Batch 039

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty entries on Android Gradle installation and one-click deployment, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 21,301 translated, 8,421 empty, 0 fuzzy of 29,722; all 24 changed records match the verified readback. Documentation is 71.7%; failing checks remain 1,563.
- Translated game-content `assets` as `tillgångar`; preserved Godot/API identifiers, menu and button directives, file paths, shell commands, links, and UI labels.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as software names, UI labels, identifiers and technical terms.


## Batch 040

- Downloaded the full current Documentation PO, reviewed 22 consecutive empty entries on Android/iOS remote deployment, Web export server access/TLS, and dedicated servers; uploaded the complete catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,323 translated, 8,399 empty, 0 fuzzy of 29,722; all 22 changed records match the verified readback. Documentation is 71.7%; failing checks remain 1,563.
- Preserved UI setting names, exact menu directives, shell commands, code identifiers, links, and security requirements for remote access and TLS.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers, UI labels, software names and technical terms.


## Batch 041

- Downloaded the full current Documentation PO, reviewed 22 consecutive empty entries on dedicated-server binaries, export presets and server resource stripping; uploaded the complete catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,345 translated, 8,377 empty, 0 fuzzy of 29,722; all 22 changed records match the verified readback. Documentation is 71.8%; failing checks remain 1,563.
- Followed Godot's terminology distinction: `resource` objects/files are `resurser`; preserved all exact option labels, feature tags, commands and paths.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers, UI labels and technical compounds.


## Batch 042

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty entries on dedicated-server PCKs and the introduction to vector mathematics; uploaded the full catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,369 translated, 8,353 empty, 0 fuzzy of 29,722; all 24 changed records match the verified readback. Documentation is 71.9%; failing checks remain 1,563.
- Used `resurs` for Godot Resource objects; preserved class/method references, GDScript identifiers, math symbols and formatting.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as identifiers, markup, class names and technical terms.


## Batch 043

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty entries on vector geometry and matrices/transforms; repeated sources meant the full catalog updated 27 records.
- Verified exact entry-by-entry changes: 21,393 translated, 8,329 empty, 0 fuzzy of 29,722; all 27 changed records match the verified readback. Documentation is 72.0%; failing checks are back to 1,563.
- Preserved math and code identifiers, RST references and source-specific video URLs. Removed an extra RST directive from `point_a`/`point_b` after checking the Weblate diagnostic; all new units now pass.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 9.5/10 (one long-sentence note); Hunspell flags were reviewed as identifiers, URLs and technical terms.


## Batch 044

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on matrix bases, origin vectors, local/global translation and nested transforms; uploaded the whole catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,413 translated, 8,309 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.0%; failing checks are 1,563.
- Used `resurs` for the Godot texture resource and preserved method/class identifiers. Fixed the `translated_local()` RST warning by retaining the exact literal-code markup required by the source.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as code identifiers, class names and technical terms.


## Batch 045

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on matrix transforms, interpolation and Bézier curves; uploaded the whole catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,433 translated, 8,289 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.1%; failing checks are 1,563.
- Preserved Godot API names and formula markup. Removed extra literal markup around `atan2` after checking Weblate's diagnostic; the unit now passes. Kept `Godot 4.0` as the exact product version; `l10n-lint` reports only its Swedish decimal style hint.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint` (no errors), Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 9.9/10; Hunspell flags were reviewed as identifiers, class names and technical terms.


## Batch 046

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Bezier curves and random number generation; uploaded the complete catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,453 translated, 8,269 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.2%; failing checks are 1,563.
- Used `resurstyp` for the Godot curve types; preserved API references, code identifiers, random range parameters, and RST markup. Restored emphasis around `*not*` and both source occurrences of `from`/`to` in range docs after checking Weblate diagnostics.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 8.3/10 and noted a long technical explanation; Hunspell flags were reviewed as API names, identifiers and technical terms.


## Batch 047

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on weighted random selection, CSPRNG and 2D navigation; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,473 translated, 8,249 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.2%; failing checks are 1,563.
- Preserved API references, security distinctions, class markup and navigation terminology. Weblate flagged a source capitalization error: the source literal says `Astar2D`, while the Godot class is `AStar2D`. Retained the source literal to satisfy markup and avoid an editor check error; the source itself should be corrected upstream.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 9.8/10 (one long-sentence note); Hunspell flags were reviewed as identifiers, class names and technical terms.


## Batch 048

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationServer RID types, maps, regions, links, agents and 2D helper nodes; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,493 translated, 8,229 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.3%; failing checks remain 1,563.
- Kept Godot class names, RID terminology, API properties and bitmask identifiers intact; translated resource as `resurs` for NavigationPolygon.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names, identifiers and technical terms.


## Batch 049

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on 2D avoidance helpers, navigation resources, and basic NavigationServer2D setup; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,513 translated, 8,209 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.4%; failing checks remain 1,563.
- Distinguished pathfinding from avoidance, used `resurs` for NavigationPolygon and preserved API names, button labels and code identifiers. Kept the source spelling `Astar3D` where required by source markup; Godot's actual class name is `AStar3D`, so the capitalization issue originates upstream.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, Swedish prose triple-letter scan and markup/code checks passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names, UI labels and technical compounds.

## Batch 050

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationServer3D, NavigationMesh resources, and basic 3D navigation setup; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,533 translated, 8,189 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.5%; failing checks remain 1,563.
- Kept Godot API and node names intact, used `resurs` for NavigationMesh, and followed established navigation mesh terminology. This batch did not include any game-content asset terms; the agreed rule remains `asset` → `tillgång` and Godot `Resource` → `resurs`.
- `msgfmt --check` passed. `l10n-lint` terminology and default checks were run; its whole-file output contains pre-existing warnings, while capitalization warnings are unrelated to the 20 changed records. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical terms.

## Batch 051

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationServer synchronization, physics frames, and navigation queries; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,553 translated, 8,169 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.5%; failing checks remain 1,563.
- Preserved API identifiers, inline code, emphasis, RST references and class names; used `fysikbildruta`, `trådpool` and `trådsäker` consistently.
- `msgfmt --check` and all three delta-only `l10n-lint` checks (terminology, capitalization and default) passed. Swedish prose triple-letter scan passed. `svlang` rated the text 9.2/10 with one false-positive suggestion on `kommunicera`; Hunspell flags were reviewed as API names and technical compounds.

## Batch 052

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationAgent avoidance callbacks and navigation maps; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,573 translated, 8,149 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.6%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; used `undanmanövrering` for avoidance and retained Godot map/resource type names.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 053

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on navigation map synchronization, regions, mesh behavior and pathfinding; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,593 translated, 8,129 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.6%; failing checks remain 1,563.
- Preserved API identifiers, inline code, emphasis, RST references and class names; clarified navigation-region behavior, map switching and mesh baking.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 054

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on navigation mesh baking and NavigationRegion options; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,613 translated, 8,109 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.7%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; clarified mesh baking options, source geometry settings and agent-radius margins.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 055

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on 2D/3D navigation baking, voxel settings and NavigationServer baking APIs; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,633 translated, 8,089 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.8%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; clarified voxel rasterization, agent clearance settings and asynchronous baking.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 056

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on source geometry, runtime baking, and navigation mesh chunk alignment; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,653 translated, 8,069 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.9%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; clarified source geometry caching, bake bounds and border margins for chunk alignment.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 057

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on chunk edge alignment, bake performance caveats, 2D holes, and direct NavigationServer path queries; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,673 translated, 8,049 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 72.9%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; clarified thread limitations, procedural source geometry, and path queries.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 058

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on navigation path results, optimized paths and NavigationPathQueryObjects; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,693 translated, 8,029 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.0%; failing checks remain 1,563.
- Preserved API identifiers, inline code, emphasis, RST references and class names; clarified returned path arrays, optimization behavior and query parameter/result pairs.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 059

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on path post-processing, polygon corridors and path simplification; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,713 translated, 8,009 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.1%; failing checks remain 1,563.
- Preserved API identifiers, inline code, emphasis, RST references and class names; clarified funnel/edge-centered path processing and Ramer–Douglas–Peucker simplification.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 060

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on path metadata and region filters; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,733 translated, 7,989 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.1%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; clarified metadata flags and region inclusion/exclusion behavior for chunked maps.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 061

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on path search limits and NavigationAgent settings; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,753 translated, 7,969 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.2%; failing checks remain 1,563.
- Preserved API identifiers, inline code, RST references and class names; corrected source typos in prose without changing Godot API names.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 062

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationAgent path following and common movement issues; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,773 translated, 7,949 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.2%; failing checks remain 1,563.
- Preserved API identifiers, inline code, emphasis, RST references and class names; clarified update frequency, distance thresholds and synchronization timing.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 063

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationAgent backtracking and avoidance settings; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,793 translated, 7,929 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback.
- Removed extra reStructuredText code markup from `velocity_computed` after Weblate flagged it. All 20 units in this batch now report `has_failing_check=false`; the component statistics endpoint still reports 1,564 failing checks (baseline before this batch: 1,563), so its aggregate count is inconsistent with current unit-level status and is being monitored.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 064

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on avoidance behavior and NavigationObstacle baking; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,813 translated, 7,909 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.4%; failing checks remain 1,564.
- Preserved API identifiers, inline code, RST references and class names; clarified RVO assumptions, obstacle roles and voxel-based geometry removal.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 065

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on NavigationObstacle behavior, mesh carving and static/dynamic avoidance; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,833 translated, 7,889 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.5%; failing checks remain 1,564.
- Preserved API identifiers, inline code, RST references and class names; clarified static obstacle boundaries, dynamic obstacle radii and mesh baking effects.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 066

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on dynamic obstacles and navigation links; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,853 translated, 7,869 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.5%.
- Corrected Weblate's reStructuredText emphasis warning by bolding the complete compound `navigeringskarta` for source `**map**`; the unit now reports no failing check. The component aggregate still reports 1,564 failing checks (previous batch status: 1,564).
- Preserved API identifiers, inline code, RST references and class names; clarified static/dynamic links, obstacle movement and game-code handling of link traversal.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 067

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on navigation layers and debug visualization/monitoring; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,873 translated, 7,849 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.6%; failing checks remain 1,564.
- Reused verified editor labels `Synlig navigering`, `Felsök` and `Felsökare`; preserved API identifiers, inline code, emphasis, RST references and class names.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 068

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on Navigation Process monitors, mesh merging/connection behavior and actor-size maps; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,893 translated, 7,829 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.7%; failing checks remain 1,564.
- Preserved API identifiers, inline code, emphasis, RST references and class names; clarified mesh connection margins, exact vertex overlap and per-actor navigation maps.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 069

- Downloaded the full current Documentation PO, reviewed 20 consecutive empty entries on actor locomotion, area access and navigation performance topics; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,913 translated, 7,809 empty, 0 fuzzy of 29,722; all 20 changed records match the verified readback. Documentation is 73.7%; failing checks remain 1,564.
- Preserved API identifiers, inline code, RST references and class names; clarified per-state navigation maps, door access layers and performance categories.
- `msgfmt --check` and delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds.

## Batch 070

- Downloaded the full current Documentation PO, reviewed 20 empty performance guidance strings on navigation mesh baking and path queries; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,933 translated, 7,789 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation remains 73.7%; Weblate reports 1,564 failing checks.
- Preserved API identifiers, inline code and class names; retained exact technical scale value `0.001`.
- Delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. Hunspell flags were reviewed as API names and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 071

- Downloaded the full current Documentation PO, reviewed 20 empty strings on navigation performance and networking; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,953 translated, 7,769 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 73.8%; failing checks are 1,564 after correcting one RST warning.
- Preserved API identifiers, inline code, abbreviations and references. Corrected the translation to match the source's `Navigation PerformanceMonitor` content after Weblate flagged an inaccurate debug-overlay description.
- Delta-only `l10n-lint` terminology, capitalization and default checks passed. Swedish prose triple-letter scan passed. `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 072

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Godot high-level multiplayer and RPCs; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,973 translated, 7,749 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 73.9%; failing checks are 1,564 after preserving emphasis in the RPC signature example.
- Preserved API identifiers, inline code and class references. `l10n-lint` terminology, capitalization and default checks passed; Swedish prose triple-letter scan passed; `svlang` rated the text 10/10; Hunspell flags were reviewed as API names and technical terms. Full-catalog `msgfmt --check` passed.

## Batch 073

- Downloaded the full current Documentation PO, reviewed 20 empty strings on RPC options and network channels; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 21,993 translated, 7,729 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 73.9%; Weblate reports 1,565 failing checks (one new flag on the translated `multiplayer.get_remote_sender_id()` description; local lints passed, so it remains to investigate).
- Preserved code literals and references. `l10n-lint` terminology, capitalization and default checks passed; Swedish prose triple-letter scan passed; `svlang` rated the text 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 074

- Downloaded the full current Documentation PO, reviewed 20 empty strings on secure multiplayer design and HTTP usage; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,013 translated, 7,709 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.0%; failing checks remain 1,565.
- Applied the requested asset terminology as `speltillgångar`; preserved API identifiers, inline code and references. `l10n-lint` terminology, capitalization and default checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 9.2/10 with one dictionary false positive on `kommunicera`; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 075

- Downloaded the full current Documentation PO, reviewed 20 empty strings on HTTP requests and TLS certificates; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,033 translated, 7,689 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.1%; failing checks remain 1,565.
- Applied `speltillgångar` for game assets; preserved code literals, emphasis, links and references. `l10n-lint` found no errors (one informational mixed-quotes note around the brand `Let's Encrypt`); capitalization and default checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 076

- Downloaded the full current Documentation PO, reviewed 20 empty strings on TLS certificates, WebSocket/WebRTC and profiling; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,053 translated, 7,669 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.1%; failing checks are 1,565 after correcting one punctuation warning and one repeated-word flag.
- Preserved API identifiers, inline code and references. `l10n-lint` terminology, capitalization and default checks were reviewed; two warnings were fixed. Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 077

- Downloaded the full current Documentation PO, reviewed 20 empty strings on performance measurement and direct server APIs; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,073 translated, 7,649 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.2%; failing checks are 1,565.
- Applied `tillgång` to game content and `resurs` to Godot Resource objects; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 078

- Downloaded the full current Documentation PO, reviewed 20 empty strings on server APIs, profiling, caching, languages and threading; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,093 translated, 7,629 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.3%; failing checks are 1,565.
- Applied `tillgång` to game content and `resurs` to Godot Resource objects; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed after correcting punctuation; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 079

- Downloaded the full current Documentation PO, reviewed 20 empty strings on rendering performance, batching and shader compilation; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,113 translated, 7,609 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.3%; failing checks remain 1,565.
- Applied `tillgång` to game assets; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (one informational boundary-character note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 080

- Downloaded the full current Documentation PO, reviewed 20 empty strings on shader and pipeline compilation; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,133 translated, 7,589 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.4%; failing checks remain 1,565.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (one informational boundary note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 081

- Downloaded the full current Documentation PO, reviewed 20 empty strings on pipeline precompilation features; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,153 translated, 7,569 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.5%; failing checks remain 1,565.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 082

- Downloaded the full current Documentation PO, reviewed 20 empty strings on shader baking and occlusion culling; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,173 translated, 7,549 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.6%; failing checks are 1,565 after correcting one RST cross-reference placement.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 083

- Downloaded the full current Documentation PO, reviewed 20 empty strings on LOD, instancing, lighting and large worlds; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,193 translated, 7,509 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.6%; failing checks remain 1,565.
- Applied `tillgång` to game content and retained `resurs` for Resource types; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (one punctuation note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 084

- Downloaded the full current Documentation PO, reviewed 20 empty strings on MultiMesh and GPU-animated fish; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,213 translated, 7,389 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.7%; failing checks remain 1,565.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 085

- Downloaded the full current Documentation PO, reviewed 20 empty strings on particle shaders and thread safety; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,233 translated, 7,489 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.8%; failing checks are 1,565 after correcting two missing terminal periods.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 086

- Downloaded the full current Documentation PO, reviewed 20 empty strings on navigation thread safety and Linux display servers; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,253 translated, 7,469 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.8%; failing checks are 1,567 (including unchanged brand/name entries Wayland/X11 and Bazzite, which Weblate reports as failing checks).
- Checked all 16 exact-source Translation Memory exports; no full-string TM matches. Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 087

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Wayland HDR output and Android integration; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,273 translated, 7,449 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 74.9%; failing checks remain 1,567 (the two unchanged names noted in batch 086).
- Checked exact-source TM exports for batch 086; no matches. Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 8/10 with one long-sentence notice; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 088

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android plugin v2 architecture and setup; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,293 translated, 7,429 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.0%; failing checks are 1,567 after preserving required emphasis.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (a version-number decimal note is informational); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 089

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android plugin manifests, migration and packaging; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,313 translated, 7,409 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.0%; failing checks remain 1,567.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (three punctuation/boundary notes, one version-number decimal note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 090

- Downloaded the full current Documentation PO, reviewed 20 empty strings on EditorExportPlugin APIs and Android manifests; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,333 translated, 7,389 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.1%; failing checks are 1,567 after punctuation repairs and translated descriptions added to API-only labels.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed (one boundary note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 091

- Downloaded the full current Documentation PO, reviewed 20 empty strings on GDExtension setup, Godot export and Android AAR distribution; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,353 translated, 7,369 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.2%; failing checks remain 1,567.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed after correcting one colon mismatch; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 092

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android embedding and GDExtension usage; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,373 translated, 7,349 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.2%; failing checks remain 1,567.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 9.5/10 with one long-sentence notice; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 093

- Downloaded the full current Documentation PO, reviewed 20 empty strings on embedding Godot in Android applications; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,393 translated, 7,329 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.3%; failing checks are 1,567 after fixing a typo warning and an extra end stop.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 9.5/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 094

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android export presets, AAR dependencies and build flow; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,413 translated, 7,309 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.4%; failing checks remain 1,567.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 8/10 with a long-sentence notice; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 095

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android billing and JavaClassWrapper/AndroidRuntime; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,433 translated, 7,289 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.4%; failing checks are 1,568, including a new Weblate flag on the Android plugin system description that still needs investigation.
- Preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 8.2/10 with a long-sentence notice; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 096

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Android Java APIs, app integration and native debug symbols; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,453 translated, 7,269 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.5%; failing checks remain 1,568.
- Applied `tillgång` to Android app/game content; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 097

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Google Play Console symbol uploads and Android crash-log symbolication; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,473 translated, 7,249 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.6%; failing checks remain 1,568.
- Translated the Play Console UI label `Assets` as `Tillgångar`; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 098

- Downloaded the full current Documentation PO, reviewed 20 empty strings on iOS plugin configuration, dependency declarations and static-library linking; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,493 translated, 7,229 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.6%; Weblate reports 1,568 failing checks.
- Used `tillgång` for asset-related content; preserved API identifiers, inline code and references. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 099

- Downloaded the full current Documentation PO, reviewed 20 empty strings on iOS plist settings and JavaScriptBridge web integration, callbacks and external libraries; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,513 translated, 7,209 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.7%; Weblate reports 1,569 failing checks.
- Kept API names, inline code and references intact. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 100

- Downloaded the full current Documentation PO, reviewed 20 empty strings on JavaScriptBridge and the Web export shell API; uploaded the entire catalog and downloaded it again.
- Verified exact entry-by-entry changes: 22,533 translated, 7,189 empty, 0 fuzzy of 29,722. All 20 changed records match the verified readback. Documentation is 75.8%; Weblate reports 1,577 failing checks (eight new exact-source flags are code examples/API signatures intentionally preserved verbatim).
- Preserved JavaScript identifiers, code examples and signatures; translated explanatory text. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 101

- Downloaded the full current Documentation PO, reviewed the next 20 empty strings: 13 JavaScript API signatures/types were retained untranslated because they are code/API notation; translated seven explanatory Fetch, secure-context and cross-origin isolation descriptions.
- Corrected the source typo `SharedBufferArray` to the actual API name `SharedArrayBuffer` in Swedish. Uploaded the entire catalog and downloaded it again; all seven changed records match the verified readback.
- Weblate reports 22,540 translated, 7,182 empty, 0 fuzzy of 29,722 (75.8%) and 1,577 failing checks. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 102

- Downloaded the full current Documentation PO and reviewed 20 empty strings on the Web export shell API. Translated seven explanatory sentences and retained 13 JavaScript API names, signatures, parameter names and type notation verbatim so the examples remain valid.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,560 translated, 7,162 empty, 0 fuzzy of 29,722 (75.9%) and 1,589 failing checks; most newly flagged entries are exact-source code/API strings.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 103

- Downloaded the full current Documentation PO, reviewed 20 empty strings on engine exit/debugger and Web export configuration. Translated six explanatory descriptions and retained 14 JavaScript property/type identifiers verbatim.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,580 translated, 7,142 empty, 0 fuzzy of 29,722 (75.9%) and 1,589 failing checks.
- Reviewed Weblate's `ignore-same` quality-check flag for valid code/API strings, but the API token lacks permission to edit string flags (403). No flag changes were made. All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 104

- Downloaded the full current Documentation PO, reviewed 20 empty strings on Web export configuration, Godot splash placeholders and HTML templates. Translated 16 descriptions and retained four JavaScript callback properties verbatim.
- Used established Godot Swedish UI labels `Projektinställningar > Applikation > Konfiguration` and `... > Startbild`. Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,600 translated, 7,122 empty, 0 fuzzy of 29,722 (76.0%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 105

- Downloaded the full current Documentation PO and reviewed the next 20 strings on splash-screen options, Web engine control, plugin installation and editor plugins; completed 21 records including a glossary-consistent correction of `webbeexport` to `webbexport`.
- Preserved API identifiers, project settings names and required `:button:` role text; added a Swedish gloss for the button label. Fixed the Weblate reStructuredText flag by restoring the exact required role markup.
- Uploaded the entire catalog and downloaded it again; all 21 changed records match the verified readback. Weblate reports 22,620 translated, 7,102 empty, 0 fuzzy of 29,722 (76.1%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API terms. Full-catalog `msgfmt --check` passed.

## Batch 106

- Downloaded the full current Documentation PO and reviewed 20 strings on custom-node/dock plugins, autoloads and main-screen plugins. Translated all 20, following Godot terminology such as `dockningspanel`, `autoladdning`, `insticksprogram` and `tillgångsbibliotek` where applicable.
- Kept the Godot editor tab name `AssetLib` as a product/UI identifier, consistent with the existing Swedish Godot docs, while translating ordinary asset/library references elsewhere as `tillgång`/`tillgångsbibliotek`.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,640 translated, 7,082 empty, 0 fuzzy of 29,722 (76.1%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 107

- Downloaded the full current Documentation PO and reviewed 20 strings on main-screen and import plugins. Used `resurs` for Godot resource objects and translated descriptions, import formats, parameters and UI prose while preserving API names and code.
- Corrected the example lead-in punctuation to match the required colon; Weblate reports no failing checks in this batch.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,660 translated, 7,062 empty, 0 fuzzy of 29,722 (76.2%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 108

- Downloaded the full current Documentation PO and reviewed 20 strings on import-plugin options, presets, resource generation and 3D gizmos. Kept Godot `Resource` concepts as `resurs` and translated UI prose and technical descriptions.
- Preserved source markup for API names and editor properties. Removed extra code/emphasis markup after Weblate flagged it; final API readback shows zero new failing-check flags for this batch.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,680 translated, 7,042 empty, 0 fuzzy of 29,722 (76.3%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 109

- Downloaded the full current Documentation PO and reviewed 20 strings on gizmo implementations, inspector plugins and Visual Shader integration. Kept Godot class names and Resource concepts intact; used the established Swedish `gizmo` term forms and `resurs` terminology.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback, with no new Weblate flags. Weblate reports 22,700 translated, 7,022 empty, 0 fuzzy of 29,722 (76.3%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 110

- Downloaded the full current Documentation PO and reviewed 20 strings on plugin translation domains and ``@tool`` scripts. Preserved Godot API labels and markup; added the safety warnings about editing scene trees from tool scripts.
- Matched the code example's colon and final period to the source structure; final API readback shows no new Weblate flags.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback. Weblate reports 22,720 translated, 7,002 empty, 0 fuzzy of 29,722 (76.4%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 111

- Downloaded the full current Documentation PO and reviewed 20 strings on editor tool scripts, resource-change signals, node configuration warnings and one-off EditorScript workflows. Used `resurs` for Godot resources and kept API identifiers and code intact.
- Uploaded the entire catalog and downloaded it again; all 20 changed records match the verified readback, with no new Weblate flags. Weblate reports 22,740 translated, 6,982 empty, 0 fuzzy of 29,722 (76.5%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as technical terms. Full-catalog `msgfmt --check` passed.

## Batch 112

- Downloaded the full current Documentation PO and reviewed 20 strings on running EditorScripts, edited-scene safety and rendering layers. Kept Godot API names and markup intact and used established Godot terminology.
- Restored the source's two line breaks in the rendering-layer description after lint flagged a mismatch; re-uploaded the entire catalog and read it back. All 20 changed records are in the verified catalog. Weblate reports 22,760 translated, 6,962 empty, 0 fuzzy of 29,722 (76.5%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as markup and technical/API terms. Full-catalog `msgfmt --check` passed.

## Batch 113

- Downloaded the full current Documentation PO and reviewed 20 strings on rendering abstractions, renderers, drivers and platform selection. Preserved Godot renderer names (Forward+, Mobile, Compatibility) and API/product terms.
- Uploaded the entire catalog and read it back; all 20 changed records match the verified catalog. Weblate reports 22,780 translated, 6,942 empty, 0 fuzzy of 29,722 (76.6%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed (two informational boundary notes); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/renderer terms. Full-catalog `msgfmt --check` passed.

## Batch 114

- Downloaded the full current Documentation PO and reviewed 20 strings on changing renderers, graphics-driver fallback, RenderingDevice support and hardware requirements. Preserved Godot renderer/API names and added Swedish gloss for the referenced settings path.
- Weblate flagged one markup mismatch because a bold heading had two separately emphasized source segments. Matched that emphasis in Swedish and re-uploaded the full catalog. All 20 changed records are present in the verified readback; Weblate reports 22,800 translated, 6,922 empty, 0 fuzzy of 29,722 (76.7%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 115

- Downloaded the full current Documentation PO and reviewed 20 strings on renderer suitability, feature availability, hardware costs, lighting methods and OmniLights. Retained Godot renderer/API names and translated explanatory prose.
- Uploaded the entire catalog and read it back; all 20 changed records match. Weblate reports 22,820 translated, 6,902 empty, 0 fuzzy of 29,722 (76.8%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API terms and warning glyphs. Full-catalog `msgfmt --check` passed.

## Batch 116

- Downloaded the full current Documentation PO and reviewed 20 strings on per-mesh light limits, PCSS, baked lightmaps, fog, post-processing, SMAA and buffers. Preserved Godot rendering/API names.
- Uploaded the entire catalog and read it back; all 20 changed records match. Weblate reports 22,840 translated, 6,882 empty, 0 fuzzy of 29,722 (76.8%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API terms and warning glyphs. Full-catalog `msgfmt --check` passed.

## Batch 117

- Downloaded the full current Documentation PO and reviewed 20 strings on HDR color/depth precision and Viewport/SubViewport concepts. Preserved Godot class names and linked API identifiers; added Swedish glosses for key Viewport concepts.
- Uploaded the entire catalog and read it back; all 20 changed records match. Weblate reports 22,860 translated, 6,862 empty, 0 fuzzy of 29,722 (76.9%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 118

- Downloaded the full current Documentation PO and reviewed 20 strings on Viewport cameras, World3D/World2D separation, nested SubViewports, scaling and debug drawing. Preserved Godot class names and required references.
- Weblate flagged two strings: one translated final period absent from the source and one missing `:ref:`class_Viewport`` link. Corrected both, re-uploaded the full catalog, and verified the readback. All 20 changed records match; Weblate reports 22,880 translated, 6,842 empty, 0 fuzzy of 29,722 (76.9%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 9.1/10 with one sentence-length note; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 119

- Downloaded the full current Documentation PO and reviewed 20 strings on Debug Draw modes, SubViewport clear/update behavior and multi-resolution settings. Kept UI identifiers and code names intact, preserving the `:ui:` label while adding a Swedish gloss.
- Checked Weblate flags on changed strings and fixed three reStructuredText/end-markup issues: removed an unmatched final period, removed extra inline code spans, and restored a required reference while eliminating an extra reference elsewhere. Re-uploaded the full catalog and verified the readback; all changed records match and the aggregate failing count returned to 1,589. Weblate reports 22,900 translated, 6,822 empty, 0 fuzzy of 29,722 (77.0%).
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 120

- Downloaded the full current Documentation PO and reviewed 20 strings on runtime stretch settings, integer/fractional scaling and pixel-art rendering. Kept Godot property names, setting values and UI paths intact, adding a Swedish gloss for the referenced theme-scale setting.
- Uploaded the full catalog and verified the readback; all 20 changed records match. Weblate reports 22,920 translated, 6,802 empty, 0 fuzzy of 29,722 (77.1%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/UI terms. Full-catalog `msgfmt --check` passed.

## Batch 121

- Downloaded the full current Documentation PO and reviewed 20 strings on fullscreen behavior, recommended resolution settings, stretch modes, asset resolution and DPI awareness. Translated ordinary 2D assets as `tillgångar`; retained exact Godot setting/property labels and added Swedish glosses for setting paths.
- Uploaded the full catalog and verified the readback; all 20 changed records match. Weblate reports 22,940 translated, 6,782 empty, 0 fuzzy of 29,722 (77.2%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/UI terms. Full-catalog `msgfmt --check` passed.

## Batch 122

- Downloaded the full current Documentation PO and reviewed 20 strings on hiDPI, DPI awareness, oversampling and display scaling. Preserved Godot setting names, identifiers and references.
- Uploaded the entire catalog and verified the readback; all changed entries match. Weblate reports 22,960 translated, 6,762 empty, 0 fuzzy of 29,722 (77.2%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 123

- Downloaded the full current Documentation PO and reviewed 20 strings on jitter, stutter, shader compilation and Windows behavior. Used `skakningar` for jitter and `hackningar` for stutter; kept engine identifiers and markup intact.
- Uploaded the entire catalog and verified every changed translation against the readback. Weblate reports 22,980 translated, 6,742 empty, 0 fuzzy of 29,722 (77.3%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed (one informational boundary note around the linked Feral GameMode name); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as Godot/API/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 124

- Downloaded the full current Documentation PO and reviewed 24 strings on physics tick rate, input buffering, V-Sync, frame-rate caps, mouse polling and issue reports. Used `skakningar` for jitter and `hackningar` for stutter; preserved API identifiers, UI setting paths and markup.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,004 translated, 6,718 empty, 0 fuzzy of 29,722 (77.3%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed (numeric refresh-rate strings are intentionally identical); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/UI/technical terms and link names. Full-catalog `msgfmt --check` passed.

## Batch 125

- Downloaded the full current Documentation PO and reviewed 24 strings introducing the compositor and a custom post-processing shader effect. Used `resurs` for the Godot Compositor resource; retained exact class names, code identifiers and references.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,028 translated, 6,694 empty, 0 fuzzy of 29,722 (77.4%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed after matching source punctuation; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 126

- Downloaded the full current Documentation PO and reviewed 24 strings covering shader recompilation, render callbacks, scene buffers, compute dispatch and adding the effect in the editor. Preserved Godot API names, code identifiers, references and UI labels.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,052 translated, 6,670 empty, 0 fuzzy of 29,722 (77.5%) and 1,589 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed (the code identifier `PostProcessShader` contains the repeated letters); `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 127

- Downloaded the full current Documentation PO and reviewed 24 strings on DrawableTexture operations, blend modes, a painting example and HDR output. Kept Godot API names and identifiers intact; translated the tutorial prose and HDR terminology.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,076 translated, 6,646 empty, 0 fuzzy of 29,722 (77.6%) and 1,590 failing checks. Queried all newly translated targets with the Weblate API; none is marked with a failing check. The aggregate count increased by one independently of this batch's units.
- All three delta-only `l10n-lint` checks passed (one informational boundary note around inline code); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 128

- Downloaded the full current Documentation PO and reviewed 24 strings covering HDR setup and output behavior. Kept project setting names, Godot API references and platform identifiers intact; translated the explanatory prose and SDR/HDR terminology.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,100 translated, 6,622 empty, 0 fuzzy of 29,722 (77.7%) and 1,592 failing checks. Queried newly translated targets through the API; none is marked as failing.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 8.6/10 with one sentence-length advisory; Hunspell flags were reviewed as API/settings/markup terms. Full-catalog `msgfmt --check` passed.

## Batch 129

- Downloaded the full current Documentation PO and reviewed 24 strings on HDR output ranges, tonemapping and reference luminance. Preserved Godot API references and technical setting names while translating the prose.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,124 translated, 6,598 empty, 0 fuzzy of 29,722 (77.8%) and 1,594 failing checks. Queried newly translated targets through the API; none is marked as failing.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/reference/technical terms. Full-catalog `msgfmt --check` passed.

## Batch 130

- Downloaded the full current Documentation PO and reviewed 24 strings introducing godot-cpp, C++ modules and version compatibility. Used the preferred Swedish `kodförråd` for repository and `tillgång` for the Asset Store concept; retained exact API and product identifiers.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,148 translated, 6,574 empty, 0 fuzzy of 29,722 (77.8%) and 1,595 failing checks.
- All three delta-only `l10n-lint` checks passed after resolving one capitalization advisory; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/product terms. Full-catalog `msgfmt --check` passed.

## Batch 131

- Downloaded the full current Documentation PO and reviewed 24 strings in the godot-cpp build setup and C++ source example. Used the preferred `kodförråd` for repository; preserved filenames, identifiers, code and product names.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,172 translated, 6,550 empty, 0 fuzzy of 29,722 (77.9%) and 1,595 failing checks.
- All three delta-only `l10n-lint` checks passed (source-equals-translation notices were file paths); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 132

- Downloaded the full current Documentation PO and reviewed 24 strings in the C++ GDExtension setup tutorial, covering registration files, SCons, library configuration and a Godot scene example. Preserved filenames, identifiers and technical markup.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,196 translated, 6,526 empty, 0 fuzzy of 29,722 (78.0%) and 1,596 failing checks.
- All three delta-only `l10n-lint` checks passed after matching source punctuation (unchanged notices were file paths); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 133

- Downloaded the full current Documentation PO and reviewed 24 strings on C++ GDExtension properties, signals and the SCons build system. Preserved Godot API names, code identifiers, UI labels and references.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,220 translated, 6,502 empty, 0 fuzzy of 29,722 (78.1%) and 1,599 failing checks.
- All three delta-only `l10n-lint` checks passed (unchanged notices were code file paths); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 134

- Downloaded the full current Documentation PO and reviewed 24 strings on the SCons build system, IDE setup, platform binaries and custom API files. Used `kodförråd` for repository and retained exact commands, filenames and identifiers.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,268 translated, 6,454 empty, 0 fuzzy of 29,722 (78.2%) and 1,604 failing checks. API inspection found three newly translated command-only entries (`scons`, `scons --help`, `scons --clean`) flagged by Weblate although their targets must remain identical to their executable commands.
- All three delta-only `l10n-lint` checks passed (file command strings were intentionally unchanged; one informational inline-link boundary note); Swedish prose triple-letter scan passed; `svlang` rated it 9.3/10 with a sentence-length note caused by joining command examples; Hunspell flags were reviewed as API/build terms. Full-catalog `msgfmt --check` passed.

## Batch 135

- Downloaded the full current Documentation PO and reviewed 24 strings on custom C++ binding-generator hooks and CMake configuration. Preserved exact option names, identifiers and technical markup.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,268 translated, 6,454 empty, 0 fuzzy of 29,722 (78.2%) and 1,604 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/build terms. Full-catalog `msgfmt --check` passed.

## Batch 136

- Downloaded the full current Documentation PO and reviewed 24 strings in the CMake walk-through, covering source/build directories, generators, options and Windows builds. Preserved command flags, identifiers and technical markup.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,292 translated, 6,430 empty, 0 fuzzy of 29,722 (78.3%) and 1,604 failing checks.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/command terms. Full-catalog `msgfmt --check` passed.

## Batch 137

- Downloaded the full current Documentation PO and reviewed 24 strings on Windows, Emscripten and Android CMake configurations, then introduced godot-cpp API and core types. Used `kodförråd` for repository and preserved commands, platform identifiers and API names.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,316 translated, 6,406 empty, 0 fuzzy of 29,722 (78.4%) and 1,604 failing checks.
- All three delta-only `l10n-lint` checks passed (one informational inline-code boundary note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/command terms. Full-catalog `msgfmt --check` passed.

## Batch 138

- Downloaded the full current Documentation PO and reviewed 24 strings on C++ core types and GDExtension documentation generation. Preserved Godot API names, XML/code markup, commands and UI labels.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,340 translated, 6,382 empty, 0 fuzzy of 29,722 (78.5%) and 1,604 failing checks.
- All three delta-only `l10n-lint` checks passed (one informational inline-code boundary note); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/code terms. Full-catalog `msgfmt --check` passed.

## Batch 139

- Downloaded the full current Documentation PO and reviewed 24 strings on building a Sphinx-based documentation site and reading the Godot API reference. Used `kodförråd` for repository and `resurs` for Godot Resource objects; preserved class names and UI labels.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,364 translated, 6,358 empty, 0 fuzzy of 29,722 (78.6%) and 1,605 failing checks. The sole newly failing target is a standalone C++ reference whose target must match its source exactly.
- All three delta-only `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/UI/file terms. Full-catalog `msgfmt --check` passed.

## Batch 140

- Downloaded the full current Documentation PO and reviewed 24 strings explaining the Godot class reference tables for properties, methods, signals, enumerations and constants. Preserved exact API terms and UI headings.
- Uploaded the entire catalog and verified the complete populated catalog against the readback. Weblate reports 23,388 translated, 6,334 empty, 0 fuzzy of 29,722 (78.6%) and 1,605 failing checks.
- All three delta-only `l10n-lint` checks passed (informational boundary notes around inline-code labels); Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API/UI terms. Full-catalog `msgfmt --check` passed.

## Batch 141

- Downloaded the full current Godot Documentation PO, reviewed 24 newly untranslated strings on API method descriptions, editor output, remote deployment and run-instance settings. Applied the user's terminology preference: *asset* → **tillgång**, while Godot's `Resource` type remains **resurs**. Corrected five inconsistent Swedish setting labels encountered in this section.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,412/29,722 translated (78.7%), 0 fuzzy and 1,605 failing checks. Upload accepted all 29 changed entries (24 new translations and 5 label corrections).
- Delta-only terminology, capitalization and general `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as API identifiers, markup, and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 142

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering launch arguments, debugger breakpoints, debug settings and the Output panel. Preserved Godot identifiers and localized UI labels in Swedish sentence case.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,436/29,722 translated (78.8%), 0 fuzzy and 1,605 failing checks. All 24 new translations were accepted.
- Exact-match suggestions were checked in the translation memory; no matching source entries were found. Delta-only terminology, capitalization and general `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as identifiers, markup and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 143

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering GDScript and engine print methods, console output, BBCode, ANSI codes and debugger expression evaluation. Preserved method identifiers, markup and references.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,460/29,722 translated (78.9%), 0 fuzzy and 1,605 failing checks. All 24 new translations were accepted.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as identifiers, markup and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 144

- Downloaded the full current Godot Documentation PO and corrected 57 existing translations, including inconsistent uses of *asset* as **tillgång**, the distinction between **tillgångsbutik** and **tillgångsbibliotek**, and several clearly unrelated headings and link labels. Preserved Godot's `Resource` concept as **resurs**.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,460/29,722 translated (78.9%), 0 fuzzy and 1,604 failing checks. All 57 corrections were accepted; Weblate's failing count decreased by one.
- The glossary confirmed Asset → tillgång and Resource → resurs. Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; Swedish prose triple-letter scan passed; `svlang` rated it 10/10; Hunspell flags were reviewed as identifiers, markup and technical compounds. Full-catalog `msgfmt --check` passed.

## Batch 145

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering debugger expressions, the profiler and Visual Profiler. Preserved expressions, API references, rendering mode identifiers and formatting.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,484/29,722 translated (79.0%), 0 fuzzy and 1,604 failing checks. All 24 new translations were accepted.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and markup. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 146

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering profiler metrics, bandwidth and performance graphs. Corrected the existing `Monitors` label to **Mätvärden** and preserved profiler/API identifiers.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,508/29,722 translated (79.0%), 0 fuzzy and 1,604 failing checks. All 25 changes were accepted.
- One exact translation-memory match was checked in context. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and markup. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 147

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering profiler measurement scopes, manual timing and the ObjectDB profiler. Preserved code and API references and used Swedish digit grouping.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,532/29,722 translated (79.1%), 0 fuzzy and 1,609 failing checks. All 24 new translations were accepted. Weblate now flags five of these units; its API exposes the per-unit flag but not the individual check reasons.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only capitalization and general `l10n-lint` checks passed. The terminology check reported one repeated-`000` false positive for the correctly grouped number `1 000 000`; no other terminology issue was reported. Each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and markup. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 148

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering ObjectDB snapshot comparison, class instances, object references and scene-tree inspection. Preserved Godot identifiers and UI terminology.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,556/29,722 translated (79.2%), 0 fuzzy and 1,611 failing checks. All 24 new translations were accepted. Weblate flags two units in this batch; the API shows the affected targets but only exposes whether a check failed, not which check.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and markup. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 149

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering ObjectDB diff views, reference-counted instances and custom performance monitors. Standardized the Monitors UI term as **Mätvärden** and preserved class and function identifiers.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,580/29,722 translated (79.3%), 0 fuzzy and 1,613 failing checks. All 24 new translations were accepted. Weblate flags two button-description units; the API exposes only a boolean flag, not the reason.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.2/10; the sole anglicism signal was inside the protected API name `Performance.add_custom_monitor`); Hunspell flags were reviewed as identifiers and markup. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 150

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering custom performance monitors, Node processing, and groups. Corrected the existing **Debugger > Monitors** path to **Felsökare > Mätvärden** directly through the unit API after the full-file upload skipped that already translated string.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,604/29,722 translated (79.4%), 0 fuzzy and 1,614 failing checks. All 24 new translations and the terminology correction were verified. One unrelated pre-existing unit mentioning the “hit” signal is flagged; the API exposes only a boolean flag, not the reason.
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.2/10; the sole anglicism signal was inside the protected `Performance` API name); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 151

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering node access, scene instantiation, lifecycle callbacks, C# interoperability and script templates. Preserved Godot API names and clarified the distinction between a packed scene resource and an instantiated node.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,628/29,722 translated (79.5%), 0 fuzzy. All 24 new translations were accepted and the full readback matched the submitted file. Weblate reports 1,614 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 152

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering script-template paths, naming, metadata, defaults and built-in templates. Preserved case-sensitive path values, API names and code examples.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,652/29,722 translated (79.6%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,614 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 8.9/10; one passive-voice signal was reviewed and retained because the text describes automatic template behavior); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 153

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering script indentation placeholders, Expression operators and scene-switching strategies. Preserved code and API identifiers and used **resurs** for the packed-scene resource type.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,676/29,722 translated (79.7%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,615 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 154

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering scene visibility and detachment, signal decoupling, and process modes while pausing. Preserved Godot API names and used consistent Swedish UI terminology.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,700/29,722 translated (79.8%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,615 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 155

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering pause/process modes, pause menus, the file system, assets, and autoload singletons. Used **tillgång** consistently for game assets and retained **resurs** for Godot resource types.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,724/29,722 translated (79.8%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,615 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 156

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering autoload safety, a scene-switching tutorial, engine initialization and scene-tree notification order. Preserved Godot API names and used **resurs** for PackedScene resources.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,748/29,722 translated (79.9%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,616 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 157

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering scene-unique nodes and alternative node lookup methods. Standardized the concept as **scenunik nod** and preserved literal `%` lookup paths.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,772/29,722 translated (80.0%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,620 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 158

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering output logging, log rotation, flushing and crash stack traces. Kept command-line flags and project-setting keys intact while translating explanatory prose.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,796/29,722 translated (80.1%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,620 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 159

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering custom loggers and shader processor functions. Translated shader concepts consistently and preserved all API/function names.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,820/29,722 translated (80.1%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,620 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 160

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering shader data types, comments, matrices, arrays and constants. Preserved shader identifiers and numeric notation.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,844/29,722 translated (80.2%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Two shader sampler identifiers intentionally remain identical to source. Weblate reports 1,620 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 161

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering shader structs, component-wise operations, floating-point comparisons, discard behavior and uniforms. Kept shader language keywords and syntax intact.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,868/29,722 translated (80.3%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,622 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 162

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering uniform hints, texture options and shader material settings. Preserved literal shader hint values and API symbols.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,892/29,722 translated (80.4%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. One shader type label (`vec3, vec4`) intentionally remains identical to source. Weblate reports 1,623 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 163

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering enum values, source-color handling and global shader uniforms. Preserved shader identifiers and kept UI copy distinct from code literals.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,916/29,722 translated (80.5%), 0 fuzzy. All 24 translations were accepted and the full readback matched the submitted file. Weblate reports 1,624 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (minimum score 9.0/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 164

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering per-instance uniforms, their restrictions and packed vector values. Kept shader identifiers unchanged and used consistent **instansspecifik uniform** wording.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,940/29,722 translated (80.5%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Three type-name labels intentionally remain identical to source. Weblate reports 1,627 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 165

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering texture types, shader-uniform limits, built-in shader variables and type aliases. Preserved shader type identifiers and clarified 32-bit/64-bit distinctions.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,964/29,722 translated (80.6%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Five texture type labels intentionally remain identical to source. Weblate reports 1,629 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 166

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering shader sampler types and mathematical functions. Preserved literal shader signatures and translated function descriptions into Swedish mathematical terminology.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 23,988/29,722 translated (80.7%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,629 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 167

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering hyperbolic and trigonometric shader functions. Preserved shader function and parameter identifiers in signatures and code.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,012/29,722 translated (80.8%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Three parameter-directive labels intentionally remain identical to source. Weblate reports 1,634 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 168

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering tangent, inverse sine/cosine and two-argument arc tangent functions. Preserved shader parameter names and mathematical bounds.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,036/29,722 translated (80.9%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Two parameter-directive labels intentionally remain identical to source. Weblate reports 1,638 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 169

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering two-argument arctangent and hyperbolic sine, cosine and tangent functions. Preserved shader identifiers and mathematical expressions.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,060/29,722 translated (81.0%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. One parameter-directive label intentionally remains identical to source. Weblate reports 1,641 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 170

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering inverse hyperbolic tangent and exponential/math shader functions. Preserved all function names, identifiers and domain constraints.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,084/29,722 translated (81.0%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,644 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 171

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering rounding, fractional, modulo, minimum and maximum shader functions. Preserved function names, signatures and formulas.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,108/29,722 translated (81.1%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,644 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 172

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering max, clamp, mix, fused multiply-add and interpolation functions. Preserved shader identifiers and clarified inclusive bounds.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,132/29,722 translated (81.2%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,644 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags, including the technical compound `Hermite-interpolation`, were reviewed. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 173

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering NaN/INF checks, bit reinterpretation and exponential functions. Preserved shader identifiers and distinguished bit copying from numeric conversion.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,156/29,722 translated (81.3%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,652 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 174

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering logarithms, square roots, inverse square roots and absolute values. Preserved shader identifiers and documented numeric domains.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,180/29,722 translated (81.4%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,656 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 175

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering sign, floor, round, roundEven, truncation, ceil and fractional functions. Preserved shader identifiers and clarified implementation-dependent rounding.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,204/29,722 translated (81.4%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Weblate reports 1,659 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 176

- Downloaded the full current Godot Documentation PO and reviewed 24 strings covering fractional values, modulo operations, modf and minimum-value functions. Preserved shader identifiers and clarified output-parameter behavior.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,228/29,722 translated (81.5%), 0 fuzzy. All 24 entries were accepted and the full readback matched the submitted file. Three parameter-directive labels intentionally remain identical to source. Weblate reports 1,665 failing checks overall; no new flagged unit in this batch was identified by its API search (which exposes only boolean flags).
- Exact-match suggestions were checked in the translation memory; none matched. Delta-only terminology, capitalization and general `l10n-lint` checks passed; each string was checked individually with `svlang` (10/10, no flags); Hunspell flags were reviewed as identifiers and technical terms. Swedish prose triple-letter scan and full-catalog `msgfmt --check` passed.

## Batch 177

- Downloaded the full current Godot Documentation PO and reviewed 24 consecutive missing entries covering shader `max`, `clamp`, and `mix` functions. Preserved signatures, parameter names, mathematical expressions, and directives.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,252/29,722 translated (81.5%), 0 fuzzy. All 24 entries were accepted and the complete readback matched the submitted file. Weblate reports 1,674 failing checks overall; no new flagged unit was identified by its API search (which exposes only boolean flags).
- `msgfmt --check` passed on submitted and readback catalogs. Delta-only general/terminology lint and capitalization checks passed. `svlang` writing-rule run was performed; full-catalog automated output includes numerous markup/identifier artifacts, so new prose is manually reviewed. Hunspell flags were reviewed as identifiers and technical terminology. A scan found no triple-identical letters in the new batch; existing full-catalog matches are technical terms, identifiers or properly spelled `vägggeometri` (three g's across the compound boundary).

## Batch 178

- Downloaded the prior full verified catalog and reviewed 24 consecutive missing entries covering shader `mix` boolean selection and `fma` precision rules. Preserved all code expressions, identifiers and API directives.
- Uploaded the complete catalog and verified the entire populated catalog against a full readback: 24,276/29,722 translated (81.6%), 0 fuzzy. All 24 entries were accepted and the full readback matched. Weblate reports 1,679 failing checks overall; no new flagged unit was identified by its API search (boolean-only).
- `msgfmt --check` passed. Delta general/terminology and capitalization lints passed. `svlang skrivregler` found no findings. Hunspell candidates were technical terms/identifiers (`fma`, `float`, `step`, `param`, etc.). No triple-letter repetitions in this batch.

## Batch 179

- Reviewed the next 24 strings covering shader step/smoothstep functions, NaN/infinity checks, and float bit conversions. Kept all code identifiers, formulas, and signatures unchanged.
- Full catalog upload accepted all 24 changes; full readback matched exactly: 24,300/29,722 translated (81.7%), 0 fuzzy. Weblate failing checks: 1,680.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/type identifiers and domain terminology. Triple-identical-letter scan found none in this batch.

## Batch 180

- Reviewed the next 24 strings covering integer/unsigned bit conversions, vector math functions, and matrix component multiplication. Preserved all API names, signatures, and inline references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,324/29,722 translated (81.8%), 0 fuzzy. Weblate failing checks: 1,682.
- `msgfmt --check`, delta terminology/general/capitalization lints, and `svlang skrivregler` passed. Hunspell candidates were API identifiers and accepted technical vocabulary. No triple-letter runs in this batch.

## Batch 181

- Reviewed 24 strings covering matrix functions and vector length/distance/dot/cross/normalize/reflection signatures. Preserved all identifiers, math expressions, and cross-references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,348/29,722 translated (81.9%), 0 fuzzy. Weblate failing checks: 1,682.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as function names and accepted technical vocabulary. No triple-letter runs in this batch.

## Batch 182

- Reviewed the next 24 strings covering reflection/refraction, `faceforward`, and component-wise matrix multiplication. Preserved shader identifiers, code, directives, and function signatures.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,372/29,722 translated (81.9%), 0 fuzzy. Weblate failing checks: 1,684.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers and technical terminology. No triple-letter runs in this batch.

## Batch 183

- Reviewed the next 24 strings covering outer products, transpose/determinant/inverse, and vector comparison functions. Preserved identifiers, operators, and API references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,396/29,722 translated (82.0%), 0 fuzzy. Weblate failing checks: 1,684.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell candidates were API names and technical compounds. No triple-letter runs in this batch.

## Batch 184

- Reviewed the next 24 strings covering vector comparison operators and boolean vector functions. Preserved shader identifiers, operators, and markup references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,420/29,722 translated (82.1%), 0 fuzzy. Weblate failing checks: 1,684.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were API identifiers/type fragments. No triple-letter runs in this batch.

## Batch 185

- Reviewed the next 24 strings covering equality/boolean-vector operations and shader texture-size/query signatures. Preserved all operators, API identifiers, and markup.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,444/29,722 translated (82.2%), 0 fuzzy. Weblate failing checks: 1,686.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were API identifiers/type fragments. No triple-letter runs in this batch.

## Batch 186

- Reviewed the next 24 strings covering texture LOD queries, texture sampler signatures, projected reads, and custom mipmap reads. Preserved all sampler signatures, identifiers, and API references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,468/29,722 translated (82.3%), 0 fuzzy. Weblate failing checks: 1,686.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were API names and type fragments. No triple-letter runs in this batch.

## Batch 187

- Reviewed the next 24 strings covering projected texture reads, explicit gradients, texel fetch, and derivative functions. Kept all sampler signatures, shader names, and technical abbreviations intact.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,492/29,722 translated (82.4%), 0 fuzzy. Weblate failing checks: 1,686.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/type identifiers. No triple-letter runs in this batch.

## Batch 188

- Reviewed the next 24 strings covering shader derivatives and texture-size queries. Source says “course granularity” for the coarse variants; translated by intended technical meaning as “grov granularitet”.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,516/29,722 translated (82.4%), 0 fuzzy. Weblate failing checks: 1,687.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/type identifiers and technical terminology. No triple-letter runs in this batch.

## Batch 189

- Reviewed the next 24 strings covering texture-size details, LOD queries, mipmap-level queries, and texture sampler overloads. Preserved shader identifiers and signatures.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,540/29,722 translated (82.5%), 0 fuzzy. Weblate failing checks: 1,688.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers and technical terminology. No triple-letter runs in this batch.

## Batch 190

- Reviewed the next 24 strings covering texture sampling, shadow-coordinate behavior, projected lookups, and explicit LOD. Preserved Dsub/Dref, λbase, sampler/API names, signatures, and reference markup.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,564/29,722 translated (82.6%), 0 fuzzy. Weblate failing checks: 1,689.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers and technical terminology. No triple-letter runs in this batch.

## Batch 191

- Reviewed the next 24 strings covering projected explicit-LOD sampling and texture gradients. Preserved shader formulas, Greek symbols, sampler/API names, and Dref references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,588/29,722 translated (82.7%), 0 fuzzy. Weblate failing checks: 1,692.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers and technical terms. No triple-letter runs in this batch.

## Batch 192

- Reviewed the next 24 strings covering projected-gradient sampling, texel fetch/gather, and dFdx behavior. Preserved shader formulas, component mappings, APIs, and reference links.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,612/29,722 translated (82.8%), 0 fuzzy. Weblate failing checks: 1,696.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers and technical terms. No triple-letter runs in this batch.

## Batch 193

- Reviewed the next 24 strings covering coarse/fine derivatives, fwidth functions, and the packing-functions heading. Preserved shader identifiers and API references.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,636/29,722 translated (82.8%), 0 fuzzy. Weblate failing checks: 1,696.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as function names and technical terms. No triple-letter runs in this batch.

## Batch 194

- Reviewed the next 24 strings covering packing/unpacking floating-point values and integer representations. Preserved formats, bit ranges, API names, and signatures.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,660/29,722 translated (82.9%), 0 fuzzy. Weblate failing checks: 1,697.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers/numeric ranges and technical vocabulary. No triple-letter runs in this batch.

## Batch 195

- Reviewed the next 24 strings covering half-float unpacking and normalized signed/unsigned packing. Preserved bit widths, ranges, APIs, and signatures.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,684/29,722 translated (83.0%), 0 fuzzy. Weblate failing checks: 1,697.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as API names and technical terms. No triple-letter runs in this batch.

## Batch 196

- Reviewed the next 24 strings covering normalized signed/unsigned packing, unpacking, and bitfield operations. Preserved numeric formulas, ranges, and function references.
- Full catalog upload accepted the 24 missing entries; exact full-file readback matched: 24,708/29,722 translated (83.1%), 0 fuzzy. Weblate failing checks: 1,697.
- `msgfmt --check`, delta terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell candidates were function names and technical vocabulary. The pre-existing translation for `packUnorm4x8` describes 16-bit integers even though the function is 4×8-bit; this prior entry was left unchanged in this batch and recorded for a focused correction after confirming the corresponding Weblate unit.

## Batch 197

- Reviewed the next 24 strings covering least/most significant bit lookup, extended integer arithmetic, floating-point exponent helpers, and bitfield extraction. Preserved identifiers and output signatures.
- Full catalog upload accepted 24 translations; readback had zero mismatches: 24,732/29,722 translated (83.2%), 0 fuzzy. Weblate failing checks: 1,700.
- `msgfmt --check`, delta general/terminology/capitalization lints, and `svlang skrivregler` passed. Hunspell flags were reviewed as identifiers/technical terms. No triple-letter runs in this batch.

## Batch 198

- Downloaded the complete current Swedish Documentation PO and reviewed the next 24 entries on GLSL bitfield extraction/insertion, bit reversal, bit counting, and least-significant-bit lookup. Added 15 Swedish translations; the remaining entries are technical parameter/signature strings that Weblate accepted unchanged. Refined the wording around `base` and `bits` after Hunspell review.
- Uploaded the complete catalog through the Weblate API and downloaded the complete file again. The verified readback contains the 24 accepted entries and 3 terminology refinements with zero mismatches against the intended nonempty target values. Weblate reports 24,756/29,722 translated (83.2%), 0 fuzzy, and 1,704 failing checks (four more than before this batch, on unchanged technical strings).
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and Hunspell-SV passed. No three-identical-letter sequences. Hunspell found no unknown words after phrasing adjustments.

## Batch 199

- Downloaded the full current PO and reviewed the next 24 entries on least/most significant bit lookup and extended signed/unsigned integer multiplication. Added 16 Swedish translations; kept 8 code signatures/parameter directives untranslated.
- Full catalog upload accepted 16 translations. A complete readback verified all 16 exact changes: 24,772/29,722 translated (83.3%), 0 fuzzy. Weblate failing checks stayed at 1,704.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and Hunspell-SV passed; Hunspell's sole `-1.` flag is the literal numeric return value. No three-identical-letter sequences.

## Batch 200

- Downloaded the full current PO and reviewed the next 24 entries on unsigned addition/subtraction with carry/borrow and floating-point exponent helpers. Added 10 Swedish translations; kept code signatures and parameter directives untranslated.
- Full catalog upload accepted 10 translations. The first readback was truncated, so I downloaded it again; the complete verified readback has 10 exact changes, 24,782/29,722 translated (83.4%), 0 fuzzy. Weblate failing checks remain at 1,704.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, Hunspell-SV, and the no-three-identical-letters scan passed. Hunspell's `:sup` flags came from RST superscript markup.

## Batch 201

- Downloaded the full current PO and reviewed the next 24 entries on `frexp` and shader preprocessing. Added 10 Swedish translations; kept code signatures and parameter directives untranslated. Standardized *preprocessor* as `förprocessor` and used `mantissa` for the floating-point significand.
- Full catalog upload accepted 10 translations. Complete readback verified all 10 exact changes: 24,792/29,722 translated (83.4%), 0 fuzzy. Weblate failing checks remain at 1,704.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and the Swedish triple-letter scan passed. Hunspell flags were reviewed as Godot/GLSL terms and compounds (`shader`, `GLSL`, `C/C++`) rather than misspellings.

## Batch 202

- Downloaded the full current PO and reviewed the next 24 entries on the `frexp` remainder and shader preprocessor. Added 8 Swedish translations; left function signatures, directives, and syntax identifiers untranslated. `preprocessor` follows the reviewed Godot term `förprocessor`.
- Full catalog upload accepted the 8 new strings; a full readback verified all 8. Two Weblate markup checks caught missing emphasis on `**never**` and `*not*`; restored both and uploaded the full catalog again. Final status: 24,800/29,722 translated (83.4%), 0 fuzzy, 1,704 failing checks, back to the prior baseline.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and the Swedish triple-letter scan passed. Hunspell flags were reviewed as established Godot/GLSL terms and compounds.

## Batch 203

- Downloaded the full current PO and reviewed the next 24 entries on `#define`/`#undef` macro behavior. Added 5 Swedish translations and left directive/syntax-only entries untranslated.
- Full catalog upload accepted 5 translations. Readback caught one missing emphasis on *concatenation*; translated as *sammanfogning*, restored emphasis, and uploaded again. Final full readback matches all 5 intended changes: 24,805/29,722 translated (83.4%), 0 fuzzy. Failing checks returned from 1,705 to 1,704.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and the Swedish triple-letter scan passed. Hunspell flags reviewed as Godot terminology/compounds.

## Batch 204

- Downloaded the full current PO and reviewed the next 24 entries on `#if` directives and conditional compilation. Added 4 Swedish translations; left syntax labels/directives and parameter signatures untranslated.
- Full catalog upload accepted 4 translations. A Weblate check identified a missing code literal (`condition`); added it, reuploaded the full catalog, and verified the final four changes. Status: 24,809/29,722 translated (83.4%), 0 fuzzy, 1,704 failing checks, unchanged from baseline.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization checks, `svlang skrivregler`, and the Swedish triple-letter scan passed. Hunspell flags reviewed as code-adjacent compounds and identifiers.

## Batch 205

- Downloaded the full current PO and reviewed the next 24 entries on `defined()` checks and runtime `if` statements. Added 4 translations; left syntax directives/headings untranslated.
- Full catalog upload accepted 4 translations. Readback and `msgfmt --check` verified all 4 exact changes: 24,813/29,722 translated (83.5%), 0 fuzzy. Weblate failing checks remain 1,704.
- `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the no-three-identical-letters scan passed. One informational boundary-character notice is due to the translated text beginning with an RST reference; markup and target were retained.

## Batch 206

- Downloaded the full current PO and reviewed the next 24 entries on shader runtime branches, static branching, and VGPR register pressure. Added 3 Swedish translations; left directive/syntax-only entries untranslated.
- Full catalog upload accepted 3 translations. Complete readback and `msgfmt --check` verified all 3 exact changes: 24,816/29,722 translated (83.5%), 0 fuzzy. Weblate failing checks remain 1,704.
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags were reviewed as shader/graphics terms and compound forms.

## Batch 207

- Downloaded the full current PO and reviewed the next 24 entries on `#elif` conditional-compilation behavior and `defined()`. Added 2 Swedish translations; left directives and syntax labels untranslated.
- Full catalog upload accepted 2 translations; complete readback plus `msgfmt --check` verified both exact changes: 24,818/29,722 translated (83.5%), 0 fuzzy. Weblate failing checks remain 1,704.
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags reviewed as code-adjacent hyphenation.

## Batch 208

- Downloaded the full current PO and reviewed the next 24 entries on `#ifdef`. Added one explanatory Swedish translation; left directive/syntax-only entries untranslated.
- Full catalog upload accepted the translation. Complete readback and `msgfmt --check` verified its exact change: 24,819/29,722 translated (83.5%), 0 fuzzy. Weblate failing checks remain 1,704.
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags reviewed as code-adjacent hyphenation.

## Batch 209

- Downloaded the full current PO and reviewed the next 24 entries on `#elifdef` limitations. Added one Swedish explanatory translation and left directive/syntax-only strings untranslated.
- Full catalog upload accepted the translation. Readback and `msgfmt --check` verified its exact change: 24,820/29,722 translated (83.5%), 0 fuzzy. Weblate failing checks remain 1,704.
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed.

## Batch 210

- Downloaded the full current PO and reviewed the next 24 entries: GLSL function signatures, directives, syntax examples, and parameter headings. Kept code/identifier content unchanged and translated the five `param` labels as `parametern`.
- Full catalog upload accepted 24 entries. Exact full readback matched the uploaded values: 24,844/29,722 translated (83.6%), 0 fuzzy. Failing checks rose from 1,704 to 1,708 on source-identical code/syntax entries.
- `msgfmt --check`, delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags are source identifiers/API tokens retained in code signatures.

## Batch 211

- Downloaded the full current PO and reviewed the next 24 entries on `#ifndef`, `#else`, `#endif`, `#error`, and `#include`. Added Swedish text for the explanatory entries and marked code directives/syntax as unchanged where appropriate; translated visible editor menu labels and file-system dock text.
- Full catalog upload accepted 24 entries. One Weblate failure was traced to the `#include` explanation and its wording refined to “undvika kodduplicering” / “omdefinieras”. Full readback matches all 24 targets and passes `msgfmt --check`: 24,868/29,722 translated (83.7%), 0 fuzzy. Weblate reports 1,709 failing checks; one remains on the `#include` explanation for follow-up.
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags were reviewed as API terms and shader compounds.

## Batch 212

- Downloaded the full current PO and reviewed the next 24 entries across shader preprocessor settings, renderer constants, spatial shaders, and depth/scattering render modes. Marked unchanged code constants and render-mode identifiers as translated without altering their spelling; translated surrounding prose.
- Full catalog upload accepted 24 entries. Exact full readback matched the uploaded values and passes `msgfmt --check`: 24,892/29,722 translated (83.8%), 0 fuzzy. Weblate failing checks are 1,711 (two added on unchanged technical strings).
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags are source identifiers, proper names, and technical compounds.

## Batch 213

- Downloaded the full current PO and reviewed the next 24 entries on wireframe/debug modes, diffuse/specular models, fog, and stencil behavior. Added Swedish descriptions and preserved renderer mode/API identifiers.
- Full catalog upload accepted 24 entries. Exact full readback matched the uploaded values and passes `msgfmt --check`: 24,916/29,722 translated (83.8%), 0 fuzzy. Weblate failing checks are 1,713 (two added on unchanged technical identifiers).
- Delta `l10n-lint` general/terminology/capitalization, `svlang skrivregler`, Hunspell-SV, and the Swedish triple-letter scan passed. Hunspell flags reviewed as Godot rendering terms and retained identifiers.

### Batch 214

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added 24 translations for spatial shader stencil operations and descriptions.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Hunspell-SV passed; no Swedish triple-letter sequences.
- Weblate: 24,940 / 29,722 translated (83.9%), 0 fuzzy, 1,713 failing checks. The failing-check count did not increase in this batch; remaining checks include technical/code entries.

### Batch 215

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all changed translations match).
- Added translations for shader built-ins, constants and spatial shader descriptions (25 catalog entries; one repeated source string occurs at two catalog locations).
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers, proper names and some technical compounds for manual review.
- Weblate: 24,965 / 29,722 translated (84.0%), 0 fuzzy, 1,717 failing checks (up by 4, primarily source-identical shader type declarations).

### Batch 216

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader built-ins and camera/view descriptions; code identifiers and shader type declarations remain unchanged.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers and technical terms for manual review.
- Weblate: 24,989 / 29,722 translated (84.1%), 0 fuzzy, 1,718 failing checks (up by 1).

### Batch 217

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for spatial shader vertex attributes and model transforms; code identifiers remain unchanged.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers and inflected graphics terms for manual review.
- Weblate: 25,013 / 29,722 translated (84.2%), 0 fuzzy, 1,719 failing checks (up by 1).

### Batch 218

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader depth, fragment, and screen-space documentation; identifiers and shader type declarations remain unchanged.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers and technical terms for manual review.
- Weblate: 25,037 / 29,722 translated (84.2%), 0 fuzzy, 1,722 failing checks (up by 4, primarily unchanged shader declarations).

### Batch 219

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for normal maps, alpha controls, and material properties; shader identifiers remain unchanged.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers and rendering terminology for manual review.
- Weblate: 25,061 / 29,722 translated (84.3%), 0 fuzzy, 1,726 failing checks (up by 4, primarily unchanged shader declarations).

### Batch 220

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for clearcoat, subsurface scattering, backlighting, ambient occlusion, emission, and shader lighting documentation.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Hunspell flags code identifiers and rendering terminology for manual review.
- Weblate: 25,085 / 29,722 translated (84.4%), 0 fuzzy, 1,728 failing checks (up by 2, primarily unchanged shader declarations).

### Batch 221

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader light data, transparency, and CanvasItem coordinate behavior.
- QA: `msgfmt --check`, `l10n-lint` terminology/capitalization, `svlang skrivregler`, and triple-letter scan passed. Basic lint has one informational warning for a source-identical shader type declaration. Hunspell flags code identifiers and graphics terms for manual review.
- Weblate: 25,109 / 29,722 translated (84.5%), 0 fuzzy, 1,729 failing checks (up by 1).

### Batch 222

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for CanvasItem coordinates, texture/color behavior, and canvas shader built-ins.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and graphics terms for manual review.
- Weblate: 25,133 / 29,722 translated (84.6%), 0 fuzzy, 1,731 failing checks (up by 2, primarily unchanged shader declarations).

### Batch 223

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for CanvasItem texture/color behavior, normal maps, and 2D light inputs.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and graphics terms for manual review.
- Weblate: 25,157 / 29,722 translated (84.6%), 0 fuzzy, 1,731 failing checks (unchanged).

### Batch 224

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for 2D light inputs, signed distance field helpers, and GPU/CPU particle shader documentation.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and graphics terminology for manual review.
- Weblate: 25,181 / 29,722 translated (84.7%), 0 fuzzy, 1,732 failing checks (up by 1).

### Batch 225

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for particle process built-ins and particle emission flags.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and particle graphics terminology for manual review.
- Weblate: 25,205 / 29,722 translated (84.8%), 0 fuzzy, 1,734 failing checks (up by 2, primarily unchanged shader declarations).

### Batch 226

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for particle emitter properties, restart states, and collision data.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and particle-system terms for manual review.
- Weblate: 25,229 / 29,722 translated (84.9%), 0 fuzzy, 1,734 failing checks (unchanged).

### Batch 227

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for particle emitters and the sky shader rendering/update workflow. Rendering terminology uses “strålningskubkarta” for radiance cubemaps.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader terminology for manual review.
- Weblate: 25,253 / 29,722 translated (85.0%), 0 fuzzy, 1,734 failing checks (unchanged).

### Batch 228

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for sky shader resolution passes and light properties; radiance cubemaps are termed “strålningskubkartor”.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader names for manual review.
- Weblate: 25,277 / 29,722 translated (85.0%), 0 fuzzy, 1,741 failing checks (up by 7, mostly source-identical code declarations).

### Batch 229

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for sky shader parameters and fog shader overview/inputs; radiance cubemap terminology remains “strålningskubkarta”.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and volumetric rendering terms for manual review.
- Weblate: 25,301 / 29,722 translated (85.1%), 0 fuzzy, 1,741 failing checks (unchanged).

### Batch 230

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for fog volume properties and texture blit shader behavior, including shader modes and texture inputs.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader API terminology for manual review.
- Weblate: 25,325 / 29,722 translated (85.2%), 0 fuzzy, 1,744 failing checks (up by 3, largely source-identical declarations).

### Batch 231

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader material assignment and beginner shader tutorials; UI labels and resource terminology were localized consistently.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,349 / 29,722 translated (85.3%), 0 fuzzy, 1,746 failing checks (up by 2, mainly source-identical shader declarations).

### Batch 232

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for materials, the Inspector workflow, and a beginner spatial shader/heightmap tutorial.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,373 / 29,722 translated (85.4%), 0 fuzzy, 1,750 failing checks (up by 4, primarily source-identical shader declarations).

### Batch 233

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader uniforms, terrain displacement, Fresnel approximation, and the VisualShader editor tutorial.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan (excluding URLs/code) passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,397 / 29,722 translated (85.4%), 0 fuzzy, 1,750 failing checks (unchanged).

### Batch 234

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for VisualShader editor controls, node ports, grouping, and type descriptions; UI labels were localized in their markup.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,421 / 29,722 translated (85.5%), 0 fuzzy, 1,753 failing checks (up by 3, mainly source-identical shader declarations).

### Batch 235

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for VisualShader nodes and controls, plus compute shader introduction and platform notes.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader names for manual review.
- Weblate: 25,445 / 29,722 translated (85.6%), 0 fuzzy, 1,756 failing checks (up by 3, mostly source-identical code entries).

### Batch 236

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for compute shader workgroups/invocations, buffer declarations, RenderingDevice setup, and pipeline steps.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader API terms for manual review.
- Weblate: 25,469 / 29,722 translated (85.7%), 0 fuzzy, 1,758 failing checks (up by 2, primarily unchanged code declarations).

### Batch 237

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for compute shader execution/synchronization and screen-texture behavior in 2D/3D.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and rendering API terms for manual review.
- Weblate: 25,493 / 29,722 translated (85.8%), 0 fuzzy, 1,759 failing checks (up by 1).

### Batch 238

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match). Corrected a mapping issue before upload; no misaligned translations from this batch were uploaded.
- Added translations for screen/depth/normal-roughness textures and shader preprocessor/formatting guidance.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader terminology for manual review.
- Weblate: 25,517 / 29,722 translated (85.8%), 0 fuzzy, 1,759 failing checks (unchanged).

### Batch 239

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for shader formatting and a SubViewport-based procedural planet tutorial.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,541 / 29,722 translated (85.9%), 0 fuzzy, 1,762 failing checks (up by 3, largely source-identical identifiers).

### Batch 240

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for the procedural planet tutorial and post-processing shader introduction.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and shader names for manual review.
- Weblate: 25,565 / 29,722 translated (86.0%), 0 fuzzy, 1,768 failing checks (up by 6, mostly source-identical identifiers).

### Batch 241

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for multi-pass post-processing and depth-buffer reconstruction, including the full-screen triangle method.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and graphics terms for manual review.
- Weblate: 25,589 / 29,722 translated (86.1%), 0 fuzzy, 1,771 failing checks (up by 3, largely source-identical code entries).

### Batch 242

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for UI layout/contents, anchor offsets, and responsive control positioning.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,613 / 29,722 translated (86.2%), 0 fuzzy, 1,772 failing checks (up by 1).

### Batch 243

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for UI anchors and container sizing/layout options, including the Expand/Shrink behaviors.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,637 / 29,722 translated (86.3%), 0 fuzzy, 1,772 failing checks (unchanged).

### Batch 244

- Downloaded the full Weblate PO, edited locally, uploaded the full file, and verified the complete readback (29,722 entries; all 24 batch translations match).
- Added translations for FlowContainer/CenterContainer descriptions and keyboard/controller focus navigation.
- QA: `msgfmt --check`, `l10n-lint` basic/terminology/capitalization, `svlang skrivregler`, and Swedish-letter triple scan passed. Hunspell flags code identifiers and editor terminology for manual review.
- Weblate: 25,661 / 29,722 translated (86.3%), 0 fuzzy, 1,773 failing checks (up by 1).

## Batch 245

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings about Godot GUI themes, uploaded the complete catalog, and downloaded it again.
- Verified exact entry-by-entry changes: 25,685 translated, 4,037 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.4%.
- Found and corrected three Weblate check failures: preserved the second ``font_color`` code token, restored the audio-bus reference, and translated the standalone StyleBox heading while retaining the class name. Failing checks returned to the pre-batch count of 1,773.
- Preserved Godot class names, reStructuredText targets, code identifiers, emphasis, and editor menu path. Used ``resurs`` for the Theme resource.
- ``msgfmt --check``, basic/terminology/capitalization ``l10n-lint``, ``svlang skrivregler``, Hunspell review, and Swedish triple-letter scan passed.

## Batch 246

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on theme type variations, local overrides, project themes, theme lookup order, and theme use outside controls; uploaded the entire catalog and verified the full readback.
- Verified exact changes: 25,709 translated, 4,013 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.4%; failing checks remain 1,773.
- Followed the Godot glossary: `theme type variation` → `temavarianttyp`, `theme override` → `temaåsidosättning`; retained fixed project setting labels and class identifiers.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed.

## Batch 247

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on Godot theme editing and previews, uploaded the entire catalog, and verified the complete readback.
- Verified exact changes: 25,733 translated, 3,989 empty, 0 fuzzy of 29,722; 26 changed entries and no mismatches. The 26 include 24 new translations and two capitalization corrections in existing prose references to the Inspector dock. Documentation is 86.5%; failing checks remain 1,773.
- Reused exact Godot editor labels from the Editor TM; followed the Godot glossary for `temavarianttyp`, `temapost`, and `resurs`. Retained reference targets, class names, code identifiers, and fixed UI strings.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed. One optional l10n-lint info notes the ellipsis glyph in the exact editor label `Hantera objekt...`.

## Batch 248

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on theme item import, theme type variations, and font configuration/formats; uploaded the entire catalog and verified the full readback.
- Verified exact changes: 25,757 translated, 3,965 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.6%; failing checks remain 1,773.
- Reused exact Godot editor and Properties TM labels for import controls, theme overrides, font tabs, and default font. Followed glossary `temavarianttyp` and `temaåsidosättning`; preserved class identifiers, links, extensions, and code literals.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed.

## Batch 249

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on WOFF/bitmap-font import, image character ranges, margins, glyph spacing, and kerning; uploaded the entire catalog and verified the complete readback.
- Verified exact changes: 25,781 translated, 3,941 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.7%.
- Weblate reports 1,775 failing checks, two above the prior 1,773 baseline. The failing-unit query identifies both WOFF heading units. Their wording was revised to Swedish while preserving WOFF/WOFF2 and file extensions, but Weblate still marks them; the API exposes only a boolean flag, not check reasons.
- Reused exact import-property labels from Godot Properties TM. `msgfmt --check`, default/terminology/capitalization `l10n-lint` (skipping only the number-range rule for literal code ranges such as ``0-127``), `svlang skrivregler`, Hunspell review, and markup/code/link parity checks passed. The optional l10n-lint boundary note is from a sentence beginning with literal ``.woff``.

## Batch 250

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on font loading, texture filtering, outlines and shadows, antialiasing, and hinting; uploaded the entire catalog and verified the complete readback.
- Verified exact changes: 25,805 translated, 3,917 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.8%; failing checks remain 1,775, unchanged from before this batch.
- Reused exact Godot editor and project-setting labels from the Editor/Properties TM, including the translated texture-filter path and font hinting values. Preserved links, class names, UI capitalization, and code markup.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed.

## Batch 251

- Downloaded the full current Documentation PO, reviewed the next 24 untranslated strings on font hinting, subpixel positioning, mipmaps, and MSDF rendering; uploaded the full catalog and verified the complete readback.
- The 24 new translations and one small existing copy edit (“designstorleken”) match the Weblate readback exactly: 25,829 translated, 3,893 empty, 0 fuzzy of 29,722. Documentation is 86.9%; failing checks remain 1,775, unchanged from batch 250.
- Preserved technical identifiers, links, code, and markup. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed.

## Batch 252

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on emoji fonts, icon fonts, and font fallbacks; uploaded the entire catalog and verified the complete readback exactly.
- Verified exact changes: 25,853 translated, 3,869 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 86.9%; failing checks remain 1,775, unchanged from batch 251.
- Reused the Godot editor/property translation memories for exact UI labels (`Basfont`, `Avancerat…`, `Reservlösningar`, `Lägg till element`), and checked the general FOSS term bank for fallback-font, bitmap-font, icon-font, glyph, and font-size terminology. Added these project terms to the glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected-markup parity, and Swedish triple-letter scan passed. Hunspell flags remaining in this technical batch are listed and reviewed as Godot/API identifiers, proper names, or valid technical compounds.

## Batch 253

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on font fallbacks and variable-font weights/axes; uploaded the full catalog and verified the complete readback exactly.
- Verified exact changes: 25,877 translated, 3,845 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 87.0%; failing checks remain 1,775, unchanged from batch 252.
- Reused exact Godot editor labels (`Snabbladdning`, `Läs in`, `Basfont`, `Variant`) and checked the FOSS term bank for variable-font terminology and weight names. Added the reviewed terminology to the glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected-reference/code/bold/link parity, and Swedish triple-letter scan passed. Hunspell flags remaining in this technical batch were reviewed as a reference label and valid Godot/font-typography compounds.

## Batch 254

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on simulated bold/italic, glyph spacing, and OpenType features; refreshed the full catalog immediately before upload and found no concurrent changes. Uploaded it and verified the complete readback exactly.
- Verified exact changes: 25,901 translated, 3,821 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 87.1%; failing checks remain 1,775, unchanged from batch 253.
- Reused Godot property/editor TM labels (`Framhäva`, `Förvandla`, `Extraavstånd`, `Glyf`, `Rymd`, `Topp`, `Botten`, `Metadata‑åsidosättningar`, `OpenType‑funktioner`, `Lägg till egenskap`) and the FOSS term bank for OpenType and font terminology. Added reviewed labels to the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected-reference/code/bold/link parity, and Swedish triple-letter scan passed. Hunspell flags in this batch were reviewed as references, API names, or valid technical compounds.

## Batch 255

- Downloaded the full current Documentation PO, reviewed 24 consecutive empty strings on OpenType zero/kerning/ligatures, system-font loading and font aliases; refreshed the full catalog before upload and found no concurrent changes. Uploaded it and verified the full readback exactly.
- Verified exact changes: 25,925 translated, 3,797 empty, 0 fuzzy of 29,722; 24 changed entries and no mismatches. Documentation is 87.2%; failing checks remain 1,775, unchanged from batch 254.
- Reused current Godot documentation terminology (`Granskare`, `teckensnittsalias`) and FOSS terms for `Slashed Zero`, system fonts, kerning, ligatures and CJK. Preserved font family names and the `fontconfig` name. Added the reviewed terms to the project glossary.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, protected-reference/code/emphasis/link parity, and Swedish triple-letter scan passed. Hunspell flags in this batch were reviewed as technical font terminology.

## Batch 256

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive strings in the system-font and font-prerendering tutorial, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 25,949 translated, 3,773 empty, 0 fuzzy of 29,722; 87.3%. Failing checks: 1,777 (up from 1,775 before this batch).
- Preserved font family names, Sphinx reference targets, UI capitalization and technical terms. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, reference-target parity and Swedish triple-letter scan passed.

## Batch 257

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive strings covering font glyph sources/settings and RichTextLabel/BBCode tutorial prose, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all 24 reviewed translations.
- Status after upload: 25,973 translated, 3,749 empty, 0 fuzzy of 29,722; 87.3%. Failing checks: 1,778 (up from 1,777 before this batch).
- Preserved Sphinx reference targets, localized UI labels and maintained markup. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, reference-target parity and Swedish triple-letter scan passed.

## Batch 258

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive strings in the RichTextLabel/BBCode tutorial, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 25,997 translated, 3,725 empty, 0 fuzzy of 29,722; 87.4%. Failing checks: 1,779 (up from 1,778 before this batch).
- Preserved BBCode syntax examples, API calls and Sphinx reference targets; translated tutorial prose and UI labels. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, reference-target parity and Swedish triple-letter scan passed.

## Batch 259

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive strings covering BBCode tag descriptions and class-reference tooltip guidance, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,021 translated, 3,701 empty, 0 fuzzy of 29,722; 87.5%. Failing checks: 1,782 (up from 1,779 before this batch).
- Preserved BBCode tag identifiers, placeholders and Sphinx reference targets; translated the explanatory prose and emphasis consistently.
- `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, placeholder/reference parity and Swedish triple-letter scan passed.

## Batch 260

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode tag descriptions for alignment, indentation, links and images, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,045 translated, 3,677 empty, 0 fuzzy of 29,722; 87.6%. Failing checks remain 1,782, unchanged from batch 259.
- Preserved BBCode tag names, code placeholders, escape sequences and Sphinx reference targets. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, placeholder/reference parity and Swedish triple-letter scan passed.

## Batch 261

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode tag descriptions for fonts, drop caps, OpenType features, colors, outlines and tables, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,069 translated, 3,653 empty, 0 fuzzy of 29,722; 87.7%. Failing checks remain 1,782, unchanged from batch 260.
- Preserved BBCode tag names, code placeholders, linked URL, Sphinx references and OpenType identifiers. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and Swedish triple-letter scan passed. Three source-equals-target notices are the intentionally unchanged BBCode tag identifiers.

## Batch 262

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode tag descriptions for tables, lists, escaping and Unicode direction controls, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,093 translated, 3,629 empty, 0 fuzzy of 29,722; 87.7%. Failing checks: 1,783 (up from 1,782 before this batch).
- Preserved BBCode tag names, role syntax, placeholders and external link target. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and Swedish triple-letter scan passed.

## Batch 263

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive RichTextLabel BBCode option descriptions for paragraph alignment, bidi behavior, justification, language and tab stops, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,117 translated, 3,605 empty, 0 fuzzy of 29,722; 87.8%. Failing checks: 1,787 (up from 1,783 before this batch).
- Preserved BBCode option identifiers and abbreviations, enum values, numeric examples, and API signal names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and token/reference parity passed. Source-equals-target notices are unchanged BBCode option identifiers.

## Batch 264

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive RichTextLabel BBCode URL, image and horizontal-rule option descriptions, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,141 translated, 3,581 empty, 0 fuzzy of 29,722; 87.9%. Failing checks: 1,790 (up from 1,787 before this batch).
- Preserved BBCode syntax, signal identifiers, numeric/code examples and Sphinx references. `msgfmt --check`, terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and triple-letter scan passed. Skipped l10n-lint's `percent-spacing` rule because it incorrectly flags required BBCode examples such as `height=50%`; the code values were verified unchanged.

## Batch 265

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode image-region and font-spacing option descriptions, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,165 translated, 3,557 empty, 0 fuzzy of 29,722; 88.0%. Failing checks: 1,794 (up from 1,790 before this batch).
- Preserved BBCode option identifiers and values, inline reference targets, and screen-reader descriptions. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review and token/reference parity passed. Source-equals-target notices are the intentionally unchanged option identifiers.

## Batch 266

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode font spacing, emboldening, slant, OpenType feature and named-color descriptions, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,189 translated, 3,533 empty, 0 fuzzy of 29,722; 88.1%. Failing checks: 1,802 (up from 1,794 before this batch).
- Preserved BBCode identifiers, OpenType links, inline examples and color codes; localized visible example text. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and triple-letter scan passed. Source-equals-target notices are unchanged BBCode parameter identifiers.

## Batch 267

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive BBCode table/list and animated text-effect descriptions, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,213 translated, 3,509 empty, 0 fuzzy of 29,722; 88.1%. Failing checks remain 1,802, unchanged from batch 266.
- Preserved BBCode syntax, option names, effect parameters, Unicode character references and Sphinx links. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and triple-letter scan passed.

## Batch 268

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive RichTextLabel animated-effect and custom-effect API descriptions, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,237 translated, 3,485 empty, 0 fuzzy of 29,722; 88.2%. Failing checks: 1,803 (up from 1,802 before this batch).
- Preserved BBCode tags, GDScript identifiers, custom-effect variables, and Sphinx references; translated the explanatory documentation and inspector UI labels. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, token/reference parity and triple-letter scan passed.

## Batch 269

- Downloaded the full current Godot documentation PO, reviewed 24 consecutive strings covering non-game application windows, native file dialogs, tray icons and menu bars, uploaded the complete PO, and compared the full Weblate readback against a fresh preupload snapshot plus all reviewed translations.
- Status after upload: 26,261 translated, 3,461 empty, 0 fuzzy of 29,722; 88.3%. Failing checks: 1,804 (up from 1,803 before this batch).
- Preserved API property names, Sphinx targets, supported-platform notes and editor menu markup. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, reference/markup parity and triple-letter scan passed.

## Batch 270

- Downloaded the complete current documentation PO, reviewed 24 consecutive empty entries on macOS global menus, client-side window decorations, taskbar/Dock progress reporting, and window startup behavior, then uploaded the complete PO through the Weblate API.
- Exact full-catalog readback verified all 29,722 entries: exactly 24 intended translations changed, every other translation matched the pre-upload download; 0 fuzzy. Weblate now reports 26,285 translated (88.4%), 3,437 empty, and 1,804 units with failing checks.
- Preserved all Sphinx reference targets, API identifiers, inline code, markup, and exact editor menu labels. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish three-identical-letter scan passed. Hunspell flags remaining after markup removal are documented Godot identifiers/UI names and technical compounds.
- Reviewed Godot terminology and available Swedish TM/FOSS terminology resources; applied established terms `aktivitetsfält`, `Dock`, `fönsterdekorationer`, and `förloppsindikator`.

## Batch 271

- Downloaded the full current PO, reviewed 24 consecutive empty entries on splash-screen behavior, transparent windows, and always-on-top overlays, then uploaded the complete PO through the Weblate API.
- Exact readback verified all 29,722 entries: the 24 intended changes match, and all other entries match the pre-upload file. Weblate now reports 26,309 translated (88.5%), 3,413 empty, 0 fuzzy, and 1,810 units with failing checks.
- Preserved every ProjectSettings reference target, inline value, code token, and markup. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and Swedish triple-letter scan passed. Hunspell flags here are identifiers and reference markup, with `musinmatning` manually reviewed as a valid compound.

## Batch 272

- Downloaded the full current PO and translated 24 consecutive empty entries on window overlays, high-DPI scaling, screen readers, application integration, and reducing resource use; uploaded the full catalog using the Weblate API.
- Exact readback confirmed precisely the 24 intended changes and no change to any other entry. Weblate reports 26,333 translated (88.6%), 3,389 empty, 0 fuzzy, and 1,810 units with failing checks.
- Preserved Sphinx targets, exact project setting names, markup, code values, and external link destinations. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are Godot identifiers and technical terminology.

## Batch 273

- Downloaded the full PO and completed 24 empty strings about performance and mobile support, unit testing, and portable/self-contained applications; also corrected one existing translation in the custom user directory section. Uploaded the complete catalog through the Weblate API.
- Exact readback confirmed 25 intended changes (24 new translations and 1 correction) and no other catalog changes. Weblate reports 26,357 translated (88.7%), 3,365 empty, 0 fuzzy, and 1,810 units with failing checks.
- Preserved project-setting references, markup, code values, product names, and links. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, formats, and technical compounds.

## Batch 274

- Downloaded the full PO and completed 24 empty strings about portable mode and installers, then began the XR terminology section; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed all 29,722 entries and exactly the 24 intended changes. Weblate reports 26,381 translated (88.8%), 3,341 empty, 0 fuzzy, and 1,814 units with failing checks.
- Preserved API references, command names, links, code, markup, and capitalization of product names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are software names, identifiers, and markup terms.

## Batch 275

- Downloaded the full PO and completed 24 empty strings defining VR and AR and explaining Godot's XR architecture; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the 24 intended changes and no other catalog changes. Weblate reports 26,405 translated (88.8%), 3,317 empty, 0 fuzzy, and 1,814 units with failing checks.
- Applied the Godot glossary terms for `XR`/`VR`/`AR`, `genomvisning`, `blandad verklighet`, and HMDs. Preserved XR class references, method identifiers, markup, and capitalization. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 276

- Downloaded the full PO and completed 24 empty strings about Godot's XR nodes, renderer selection, OpenXR setup, and stereoscopic output; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed precisely the 24 intended changes. Weblate reports 26,429 translated (88.9%), 3,293 empty, 0 fuzzy, and 1,814 units with failing checks.
- Preserved XR class/property/method identifiers, node names, code values, and fixed editor labels. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are identifiers, HMD/graphics terms, and markup.

## Batch 277

- Downloaded the full PO and completed 24 empty strings about XR scene setup, AR, passthrough, and environment blend modes; uploaded the complete catalog through the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,453 translated (89.0%), 3,269 empty, 0 fuzzy, and 1,814 units with failing checks.
- Applied the glossary term `genomvisning` consistently and preserved XR API/property identifiers, footnote markup, links, and code. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. A numeric informational note on version `3.0.0` is documented; there are no l10n-lint errors or warnings.

## Batch 278

- Downloaded the full PO and completed 24 empty strings about passthrough configuration, shadow-to-opacity shaders, and XR resources; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,477 translated (89.1%), 3,245 empty, 0 fuzzy, and 1,815 units with failing checks.
- Preserved the exact OpenXR property values, code, links, footnotes, and API names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are API names, code terms, and XR terminology.

## Batch 279

- Downloaded the full PO and completed 24 empty strings about Godot XR starter scripts, signals, focus and refresh rate; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed all 29,722 entries and exactly the intended 24 changes. Weblate reports 26,501 translated (89.2%), 3,221 empty, 0 fuzzy, and 1,816 units with failing checks.
- Preserved script and signal identifiers, API names, inline code, editor terms, and capitalization. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, product names, and technical compounds.

## Batch 280

- Downloaded the full PO and completed 24 empty strings about XR physics timing, visible/focused/stopped states, pose recentering, and Android export setup; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,525 translated (89.2%), 3,197 empty, 0 fuzzy, and 1,816 units with failing checks.
- Preserved signal/property names, identifiers, code tokens, and references. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, platform names, and technical compounds.

## Batch 281

- Downloaded the full PO and completed 24 empty strings about Android builds, export presets, deployment, and OpenXR settings; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed all 29,722 entries and exactly the 24 intended changes. Weblate reports 26,549 translated (89.3%), 3,173 empty, 0 fuzzy, and 1,817 units with failing checks.
- Used localized editor labels from the Godot editor TM for Project/Export/Add, Asset Store, Runnable, Use Gradle Build, XR Mode, and Action Map. Preserved command flags, file/value identifiers, API names, and capitalization. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, formats, and product names.

## Batch 282

- Downloaded the full PO and completed 24 empty strings about mono/stereo views and OpenXR reference-space behavior, including recentering; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed all 29,722 entries and exactly the intended 24 changes. Weblate reports 26,573 translated (89.4%), 3,149 empty, 0 fuzzy, and 1,817 units with failing checks.
- Preserved all OpenXR values, function calls, class references, and identifiers. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are identifiers, XR types, and technical compounds.

## Batch 283

- Downloaded the full PO and completed 24 empty strings about OpenXR blend modes, foveation, reprojection, and hand tracking; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,597 translated (89.5%), 3,125 empty, 0 fuzzy, and 1,817 units with failing checks.
- Matched existing Godot TM choices for `foveering` and `foveerad rendering`; preserved exact enum values, OpenXR identifiers, and API names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 284

- Downloaded the full PO and completed 24 empty strings about hand tracking and eye gaze, spatial entities, and the XR action map; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,621 translated (89.6%), 3,101 empty, 0 fuzzy, and 1,819 units with failing checks.
- Preserved pose/action identifiers, API names, inline code, Sphinx references, and signal capitalization. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, action names, and technical compounds.

## Batch 285

- Downloaded the full PO and completed 24 empty strings about Godot/OpenXR input-map differences and organizing actions into action sets; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,645 translated (89.7%), 3,077 empty, 0 fuzzy, and 1,819 units with failing checks.
- Preserved the editor's exact `Åtgärdskarta` wording and kept technical identifiers intact. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are source identifiers, action names, and technical compounds.

## Batch 286

- Downloaded the full PO and completed 24 empty strings about action-set creation, action types, and OpenXR poses; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,669 translated (89.7%), 3,053 empty, 0 fuzzy, and 1,820 units with failing checks.
- Matched Godot TM terminology for Åtgärdskarta and Åtgärdsuppsättning, kept all code values and API identifiers, and localized the action-set example label. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 287

- Downloaded the full PO and completed 24 empty strings about action mapping, button/trigger actions, and OpenXR interaction profiles; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,693 translated (89.8%), 3,029 empty, 0 fuzzy, and 1,820 units with failing checks.
- Preserved action/data identifiers and API names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed. Hunspell flags are code values, XR API terms, and technical compounds.

## Batch 288

- Downloaded the full PO and completed 24 empty strings about interaction-profile selection, Touch controller bindings, and adapting to user-configured controls; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,717 translated (89.9%), 3,005 empty, 0 fuzzy, and 1,821 units with failing checks.
- Preserved product/profile names, code values, and identifiers; followed the TM for “Lägg till profil” and the established Åtgärdskarta/åtgärdsuppsättning terms. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 289

- Downloaded the full PO and completed 24 empty strings about thumbstick inputs, profile recommendations, and D-pad binding modifiers; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,741 translated (89.9%), 2,981 empty, 0 fuzzy, and 1,825 units with failing checks.
- Used localized editor terms `Riktningsknapp` for D-pad directions, `D‑pad‑bindning`, `Lägg till profil`, and `Lägg till bindningsmodifierare`. Preserved input identifiers and controller family names. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 290

- Downloaded the full PO and completed 24 empty strings about D-pad settings and individual binding modifiers, including analog thresholds and haptics; uploaded the entire catalog using the Weblate API.
- Exact readback confirmed the intended 24 changes and no other catalog changes. Weblate reports 26,765 translated (90.1%), 2,957 empty, 0 fuzzy, and 1,827 units with failing checks.
- Matched the localized editor labels for Action Set, Input Path, Threshold, Center Region, Wedge Angle, Is Sticky, On/Off Haptic, On/Off Threshold, and Analog Threshold. Preserved setting values and code identifiers. `msgfmt --check`, default/terminology/capitalization `l10n-lint`, `svlang skrivregler`, Hunspell review, and triple-letter scan passed.

## Batch 291

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on OpenXR composition layers and XR interface interaction.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,789 translated, 2,933 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and technical names. Godot node identifiers, property values and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 292

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR pointer interaction, composition layer hole punching, and OpenXR hand tracking.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,813 translated, 2,909 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and technical names. Godot node identifiers, property values and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 292

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR pointer interaction, composition layer hole punching, and OpenXR hand tracking.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,813 translated, 2,909 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and technical names. Godot node identifiers, property values and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 293

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR hand tracking, controller tracking, rigged hand meshes, and skeleton modifiers.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,837 translated, 2,885 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup, Godot nodes, and XR terminology. API identifiers, settings labels and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 294

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR hand tracking settings, data sources, input actions, and pinch gestures.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,861 translated, 2,861 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed after matching source punctuation. Hunspell flags were reviewed as API/reference markup, Godot nodes, and XR terminology. API identifiers, labels, and URL were preserved. No Swedish triple-letter sequence.

## Batch 295

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on pinch and grasp gestures, Microsoft and HTC hand interaction profiles, and simple controller fallbacks.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,885 translated, 2,837 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup, OpenXR profile names and Godot/XR terms. Identifiers, URL and setting values were preserved. No Swedish triple-letter sequence.

## Batch 296

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on gesture-based input, hand tracker data, OpenXR body tracking and HTC tracker roles.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,909 translated, 2,813 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and OpenXR/Godot terms. All `/user/...` tracker paths and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 297

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on OpenXR render models, controller hardware, tracker selection and render model management.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,933 translated, 2,789 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and OpenXR/Godot terminology. URLs, identifiers, UI property values, and emphasis markup were preserved. No Swedish triple-letter sequence.

## Batch 298

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on render model nodes, signals, the OpenXR render model API and its methods.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,957 translated, 2,765 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and OpenXR/Godot terms. Method names, signals, identifiers and RST targets were preserved. No Swedish triple-letter sequence.

## Batch 299

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on render model API methods and OpenXR spatial entities, anchors, plane detection and marker tracking.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 26,981 translated, 2,741 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API terms and proper names. Chose consistent Swedish `rumsliga entiteter` / `rumsliga ankare`; no Swedish triple-letter sequence.

## Batch 300

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on OpenXR spatial entities, anchors, asynchronous workflow, and plane tracking.
- Weblate accepted 24 translations. Full-catalog review also aligned an existing translation with established terminology (`spatial capabilities` → `rumsliga funktioner`; `plane tracking` consistently uses `planspårning`). The final readback differs from the pre-batch catalog in exactly 25 entries: the 24 new translations and one terminology correction.
- Four Weblate checks initially flagged `UUID:t` as extra reStructuredText role markup. Replaced that form with `UUID-värdet`; all four units now pass. Failing checks returned from 1,831 to the pre-batch baseline of 1,827. Final statistics: 27,005 translated, 2,717 empty, 0 fuzzy of 29,722.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` pass on the final delta. Hunspell flags were reviewed as API terms and proper names. No Swedish triple-letter sequence.

## Batch 301

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR plane materials, marker tracking, and the spatial entity/plane-tracking APIs.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 27,029 translated, 2,693 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API identifiers, technical XR terms and proper names. Asset is consistently translated as `tillgång`; code identifiers, RST targets and property names were preserved. No Swedish triple-letter sequence.

## Batch 302

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on spatial contexts, discovery and update snapshots, and spatial entity queries.
- Weblate accepted 24 translations. Full catalog readback verified that exactly those 24 entries changed: 27,053 translated, 2,669 empty, 0 fuzzy of 29,722; 1,827 failing checks, unchanged.
- `msgfmt --check`, terminology and capitalization `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API identifiers, technical XR terms and markup. Established terminology and code identifiers were preserved; no Swedish triple-letter sequence.

## Batch 303

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on persistence scopes and persistent spatial anchors.
- Weblate accepted 24 translations. Full-catalog readback verified that exactly those 24 entries changed: 27,077 translated, 2,645 empty, 0 fuzzy of 29,722; 1,829 units with failing checks.
- `msgfmt --check`, terminology `l10n-lint`, and `svlang skrivregler` passed. Hunspell flags were reviewed as API/reference markup and OpenXR terminology. Code identifiers and reStructuredText targets were preserved; no Swedish triple-letter sequence.

## Batch 304

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on persistence-state components, plane tracking, plane geometry and marker tracking.
- Weblate accepted 24 translations. Full-catalog readback matches the upload exactly: 27,101 translated, 2,621 empty, 0 fuzzy of 29,722.
- Six unchanged-translation warnings on code-only reStructuredText class references were inspected in Weblate and dismissed as valid identical code references. The component's failing-check count returned to its pre-batch baseline of 1,829.
- Terminology and capitalization `l10n-lint`, `svlang skrivregler`, `msgfmt --check`, Hunspell review, and the no-triple-letter scan passed. API names and reStructuredText targets were preserved; no Swedish triple-letter sequence.

## Batch 305

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on ArUco/QR marker configuration and WebXR input documentation. Also corrected seven adjacent legacy translations: the WebXR introduction sentence, the `Controller input` heading, and literal input identifiers/descriptions for `trigger_click`, `ax_button`, `by_button`, and thumbstick X/Y movement.
- Weblate accepted 24 new translations and seven existing-value corrections. Full catalog readback verified all 31 changes: 27,125 translated, 2,597 empty, 0 fuzzy of 29,722 (91.2%).
- The unchanged-translation checks for `ax_button` and `by_button` were inspected and dismissed as valid literal WebXR input IDs. Failing checks returned to 1,829.
- Terminology and capitalization `l10n-lint`, `svlang skrivregler`, `msgfmt --check`, Hunspell review, and the no-triple-letter scan passed. API names and identifiers were preserved; no Swedish triple-letter sequence.

## Batch 306

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on WebXR controller input and visionOS XR setup. Preserved literal WebXR identifiers (including `grip_click`, `touchpad_x`, and `thumbstick_y`), code values, `Vector2`, reStructuredText targets, and product capitalization. Matched Godot TM and glossary wording for `styrplatta`, `styrspak`, `handkontroll`, and `XR‑shaders`.
- Weblate accepted 24 translations. Full-catalog readback contains exactly those 24 changes in 29,722 entries: 27,149 translated, 2,573 empty, 0 fuzzy (91.3%).
- Inspected and dismissed ten `Oförändrad översättning` checks for exact WebXR input identifiers. The component returned to the prior baseline of 1,827 failing checks.
- Godot translation memory, project glossary, FOSS terminology and capitalization `l10n-lint`, `svlang skrivregler`, `msgfmt --check`, Hunspell-sv, and the no-triple-letter scan were reviewed. All automated checks passed. Hunspell flags are code/API tokens, RST target fragments, Godot/XR product terms, or technical compounds retained by the TM.

## Batch 307

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on visionOS XR setup, passthrough backgrounds, rendering, and depth-buffer shaders. Preserved `Color(...)`, RST image substitutions, shader values, API names, inline code, and references. Followed the project glossary for visningsområde, genomvisning, djupbuffert, and the renderer name Mobile; used the Godot editor TM for XR/shader terminology.
- Weblate accepted 24 translations. Full-catalog readback contains exactly those 24 changes in 29,722 entries: 27,173 translated, 2,549 empty, 0 fuzzy (91.4%). The component has 1,827 failing checks, unchanged; exact unit queries found no newly flagged units.
- Project/FOSS terminology and capitalization `l10n-lint`, Godot editor translation-memory consistency, `svlang skrivregler`, `msgfmt --check`, Hunspell-sv, and the no-triple-letter check were reviewed. Automated checks passed. Hunspell flags are code/API values, proper names, RST identifiers, and technical XR/rendering compounds.

## Batch 308

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on visionOS depth-buffer shader setup, camera clipping planes, mobile VR, ARCore, OpenVR, and TiltFive. Preserved API names, inline code, formulas, links, plugin/product names, and capitalization. Reviewed Godot terminology and TM for `visningsområde`, `närplan`, `fjärrplan`, `stereoskopisk rendering`, and `distorsion`.
- Weblate accepted 24 translations. Full-catalog readback contains exactly those 24 changes in 29,722 entries: 27,197 translated, 2,525 empty, 0 fuzzy (91.5%).
- The unchanged-translation check on the product name `TiltFive` was inspected and dismissed. Its unit no longer has a failing check; component total returned to 1,827.
- Project/FOSS terminology and capitalization `l10n-lint`, current Godot catalog and editor TM consistency, `svlang skrivregler`, `msgfmt --check`, Hunspell-sv, and the no-triple-letter scan were reviewed. Automated checks passed. Hunspell flags are source identifiers, proper names, RST targets, and technical XR/graphics compounds.

## Batch 309

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on TiltFive, Godot XR Tools installation, hands, and locomotion. Preserved Godot capitalization, API names, inline code, links, and RST identifiers; translated GitHub **Assets** as **Tillgångar**.
- Uploaded the full PO through the Weblate API and read it back in full. All 24 reviewed entries match exactly. Corrected RST emphasis around **inte** in the TiltFive introduction; Weblate now reports no failing check for that unit. Overall: 27,221/29,722 translated (91.5
## Batch 310

- Downloaded the full current Swedish Godot Documentation catalog and reviewed 24 consecutive empty entries on XR locomotion setup: `PlayerBody`, floor/collision setup, direct and snap turning, teleportation, and advanced movement. Preserved Godot node identifiers, scene paths, RST references/directives, product names, and UI capitalization. Reused the Godot editor TM label `Instansiera barn-scen…`.
- Uploaded the full PO with the Weblate API and verified an exact 24-entry delta on complete readback. Documentation: 27,245/29,722 translated (91.6%), 2,477 empty, 0 fuzzy.
- Godot TM, project/FOSS terminology, l10n-lint, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, and the no-triple-letter check reviewed. Automated checks passed; Hunspell flags were reviewed as XR terms, node names, and code/path labels.

## Batch 311

- Downloaded the full current Swedish Godot Documentation catalog and reviewed the next 24 empty strings on XR room-scale tracking and player-body movement. Preserved all class references and code identifiers in order; followed Godot TM for `inside-out-spårning` and added `rumsskala`, `spårningsutrymme`, and `inside-out-spårning` to the project glossary.
- Uploaded the full PO with the Weblate API and verified the exact 24-entry delta on complete readback. Documentation: 27,269/29,722 translated (91.7%), 2,453 empty, 0 fuzzy.
- Godot TM, project/FOSS terminology, l10n-lint, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, and no-triple-letter checks reviewed. Automated checks passed; Hunspell flags were reviewed as XR terms, code, and compounds.

## Batch 312

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty XR room-scale units on body/origin synchronization, controller rotation and movement, collisions, and restricted areas. Preserved plain-text/code distinctions, exact inline code, class references, and Godot terminology.
- Full-catalog API upload and readback verified all 24 changes exactly. Documentation is 27,293/29,722 translated (91.8%), 2,429 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed; added `demo repository` → `demoförråd` to the project glossary.

## Batch 313

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on XR camera comfort/setup and Godot engine architecture. Preserved shader code, inline identifiers, URLs, API references, and class/document targets; translated visible reference labels where appropriate.
- Full catalog uploaded through Weblate API; exact readback delta is 24. Documentation is 27,317/29,722 translated (91.9%), 2,405 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as identifiers, URLs, and technical terms.

## Batch 314

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on engine lifecycle, common C++ methods/macros, localization, and microbenchmarking. Preserved macro names, format strings, include paths, and code tokens.
- Full Weblate API upload and readback verified all 24 changes exactly. Documentation is 27,341/29,722 translated (91.9%), 2,381 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/macro identifiers and C++ terminology.

## Batch 315

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on error macros, memory allocation, containers, and core types. Followed project terminology `behållare` and preserved C/C++ macros, code tokens, variant badge, and RST targets.
- Full Weblate API upload and readback verified all 24 changes exactly. Documentation is 27,365/29,722 translated (92.0%), 2,357 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, pipe-token, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/macro names and C++ identifiers.

## Batch 316

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on core string types, hash maps, arrays, vectors, sets, dictionaries, and spans. Preserved `|...|` type markers, C++ identifiers, code, and RST link targets; applied project term `behållare`.
- Full Weblate API upload and readback verified all 24 changes exactly. Documentation is 27,389/29,722 translated (92.1%), 2,333 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, pipe-token, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/type names and technical compounds.

## Batch 317

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on container relocation, thread safety, mutexes, math types, RIDs, and Variant. Preserved URLs, class targets, code identifiers, and API names.
- Full Weblate API upload and readback verified all 24 changes exactly. Documentation is 27,413/29,722 translated (92.2%), 2,309 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/concurrency names and technical terms.

## Batch 318

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on Variant behavior and Object/ClassDB registration. Preserved `null`, C++ macro names, inline code, and class/document targets; aligned container language with the project glossary.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,437/29,722 translated (92.3%), 2,285 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API and C++ identifiers.

## Batch 319

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on Object binding registration and exported properties. Preserved method/macro names, property paths, RST roles, and code. Used Godot UI/editor terminology for `PropertyInfo` descriptions.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,461/29,722 translated (92.3%), 2,261 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as Object/API names and C++ identifiers.

## Batch 320

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on Object signals/bindings, ownership, manual and reference-counted memory management, and dynamic casting. Preserved all C++ identifiers, code, URLs, and RST targets.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,485/29,722 translated (92.4%), 2,237 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as Object/RTTI API identifiers and technical terms.

## Batch 321

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on resource loading/saving and internal renderer architecture. Preserved `ResourceLoader`, renderer names, shader terminology, URLs, file IDs, code, and RST targets; followed the project term `resurs`.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,509/29,722 translated (92.5%), 2,213 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/rendering names and technical terms.

## Batch 322

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on mobile/compatibility rendering and Vulkan/Direct3D 12 drivers. Preserved graphics formats, API names, class/settings targets, shader terminology, and URLs.
- Full Weblate API upload/readback verified the exact 24-entry delta. A Weblate RST check required emphasis on the translation of source `*are*`; corrected it and verified that the unit check cleared. Documentation is 27,533/29,722 translated (92.6%), 2,189 empty, 0 fuzzy. Failing checks returned to 1,828 after the correction.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/rendering names and technical terms.

## Batch 323

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on Direct3D 12, Metal, OpenGL, rendering method combinations, and RenderingDevice. Preserved driver names, versions, flags, links, class targets, and shader identifiers.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,557/29,722 translated (92.7%), 2,165 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as rendering API/driver names and technical terms.

## Batch 324

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on core GLSL shaders, material shader generation, VGPR/preprocessor performance, and 2D/3D render buffer separation. Preserved shader code, format tokens, abbreviations, class/settings targets, and code references.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,581/29,722 translated (92.7%), 2,141 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as shader/API terms and code tokens.

## Batch 325

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on 2D light/buffer rendering, reverse Z, Forward+/Mobile/Compatibility lighting, shadow filtering, and temporal antialiasing. Preserved class names, code, URLs, abbreviations, and rendering API terms; used `nätresurs` for the Mesh resource limit.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,605/29,722 translated (92.8%), 2,117 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/light names and graphics terminology.

## Batch 326

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on motion vectors, FSR 2.2, GI/lightmap baking, DOF, and screen-space effects. Preserved shader/API names, acronyms, links, and class targets; retained the emphasis distinction for lightmap *bakning* and *rendering*.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,629/29,722 translated (92.9%), 2,093 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as GI/shadow/API names and technical terms.

## Batch 327

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on screen-space shader labels, sky rendering, volumetric fog, and CPU occlusion culling. Preserved Godot class names, code, URLs, markup, and renderer/API terms.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,653/29,722 translated (93.0%), 2,069 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as Godot/API terms, technical compounds, and borrowed rendering terms.

## Batch 328

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on occlusion culling, mesh LOD, and 2D coordinates/transforms. Preserved Godot class names, code, links, refs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,677/29,722 translated (93.1%), 2,045 empty, 0 fuzzy.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as Godot/API terms, technical compounds, and borrowed rendering terms.

## Batch 329

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on CanvasItem, canvas, embedder, screen, and viewport coordinate transforms. Preserved Godot class names, property references/anchors, emphasis, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,701/29,722 translated (93.2%), 2,021 empty, 0 fuzzy. Failing checks: 1,830 (two new flags require review).
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup-anchor, and three-letter-repeat checks passed. Hunspell flags were reviewed as Godot/API terms and technical compounds.

## Batch 330

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on viewport/window transforms and C++ unit testing. Preserved command flags, code literals, URLs, and class/property refs.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,725/29,722 translated (93.2%), 1,997 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as commands, API names, and technical compounds.

## Batch 331

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on C++ test suites, test cases, doctest assertions, and test macros. Preserved macros, command flags, code literals, URLs, and refs.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,749/29,722 translated (93.3%), 1,973 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as C++/doctest syntax and technical terms.

## Batch 332

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on doctest reporters, failure paths, special test tags, signal macros, and test tools. Preserved macros, refs, and code tokens.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,773/29,722 translated (93.4%), 1,949 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as C++/doctest syntax and technical terms.

## Batch 333

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings on test tools, GDScript integration tests, and C++ modules. Preserved command flags, code literals, URLs, refs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,797/29,722 translated (93.5%), 1,925 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as code/API names and technical terms.

## Batch 334

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about C++ modules, use cases, and creating/registering a module. Preserved code paths, filenames, refs, and build-system terms.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,821/29,722 translated (93.6%), 1,901 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as filenames, build-system terms, and technical compounds.

## Batch 335

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about module configuration, compilation, export templates, and external custom modules. Preserved source paths, flags, code literals, and refs.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,845/29,722 translated (93.6%), 1,877 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as filenames, code paths, and build-system terms.

## Batch 336

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about module type initialization and custom documentation generation. Preserved method names, paths, code literals, URLs, refs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,869/29,722 translated (93.7%), 1,853 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/method names, code tokens, and technical compounds.

## Batch 337

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about C++ module tests, editor icons, class inheritance, and Vendor Runtime Modules. Preserved macros, paths, command flags, refs, and literals.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,893/29,722 translated (93.8%), 1,829 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API terms, code paths, and filenames.

## Batch 338

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about Vendor Runtime Modules, GDExtension architecture, and extension configuration. Preserved API identifiers, code, refs, URLs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,917/29,722 translated (93.9%), 1,805 empty, 0 fuzzy. Failing checks remain at 1,830.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API terms, code tokens, and technical compounds.

## Batch 339

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension compatibility/reload flags, feature tags, and editor icons. Preserved setting names, code, refs, URLs, and UI option labels.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,941/29,722 translated (94.0%), 1,781 empty, 0 fuzzy. Failing checks: 1,832 (two new untranslated-label flags on preserved English UI option names).
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API terms, code, and UI labels.

## Batch 340

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about the GDExtension C interface and JSON schema. Preserved keys, identifiers, C types, literals, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,965/29,722 translated (94.0%), 1,757 empty, 0 fuzzy. Failing checks remain at 1,832.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/schema terms and technical compounds.

## Batch 341

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension JSON types, enums, handles, aliases, structs, and function pointers. Preserved schema keys, C types, literals, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 27,989/29,722 translated (94.1%), 1,733 empty, 0 fuzzy. Failing checks remain at 1,832.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as C type/API identifiers and technical terms.

## Batch 342

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension interface functions and a C example setup. Preserved API identifiers, C code, paths, filenames, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,013/29,722 translated (94.2%), 1,709 empty, 0 fuzzy. Failing checks remain at 1,832.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/C terms, paths, and technical compounds.

## Batch 343

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension setup, C struct/object integration, and wrapper APIs. Preserved signatures, code identifiers, paths, refs, and literals.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,037/29,722 translated (94.3%), 1,685 empty, 0 fuzzy. Failing checks: 1,833 (one newly flagged translated unit requires review).
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as C/GDExtension API names and code paths.

## Batch 344

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension class registration, StringName storage, object instancing, and memory cleanup. Preserved C API identifiers, paths, function names, and literals.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,061/29,722 translated (94.4%), 1,661 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as C/GDExtension identifiers and technical terms.

## Batch 345

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about GDExtension setup, property accessors, ptrcall wrappers, and instance callbacks. Preserved feature tags, API names, code, UI labels, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,085/29,722 translated (94.4%), 1,637 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/C terms and technical compounds.

## Batch 346

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about Variant calls, property metadata, and method binding. Preserved API identifiers, C types, code literals, refs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,109/29,722 translated (94.5%), 1,613 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/type identifiers and technical compounds.

## Batch 347

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about method/property binding and virtual ``_process`` integration. Preserved API identifiers, callbacks, C types, refs, and code tokens.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,133/29,722 translated (94.6%), 1,589 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/type names and technical terms.

## Batch 348

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about virtual-method callbacks, engine method binding, and custom sprite movement. Preserved method names, callbacks, code, refs, and UI labels.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,157/29,722 translated (94.7%), 1,565 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API terms, code, and UI labels.

## Batch 349

- Downloaded the full Swedish Godot Documentation catalog and reviewed 24 empty strings about signal registration/emission and Variant argument marshalling. Preserved method names, API identifiers, C types, literals, refs, and markup.
- Full Weblate API upload/readback verified the exact 24-entry delta. Documentation is 28,181/29,722 translated (94.8%), 1,541 empty, 0 fuzzy. Failing checks remain at 1,833.
- Project/FOSS terminology, capitalization, `svlang`, `msgfmt --check`, Hunspell-sv, markup, and three-letter-repeat checks passed. Hunspell flags were reviewed as API/type terms and technical compounds.


## Completion — 2026-12-07

All five Godot Swedish Weblate components report 100% translation and zero fuzzy entries. `godot-docs` is 29,722/29,722. The final full PO was read back and matched entry-by-entry. Component statistics, QA output, reviewed batches, and the final PO are archived under `completion-2026-12-07/`. Weblate still reports 1,874 documentation checks and 196 class-reference checks; the remaining twelve checks within the new documentation work are listed in the completion archive. No branch or pull request was used.
