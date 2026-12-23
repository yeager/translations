# Kodi LRPS2, Swedish review

Date: 2026-12-23
Project/component: `kodi-add-ons-game/game.libretro.lrps2`

## Activity and source

Before editing, the current Kodi component list, project and component workflow metadata, Swedish statistics, all 358 Swedish units, and the complete Swedish PO were retrieved. The project requires translation review; the component is unlocked. Current upstream source was checked out from `kodi-game/game.libretro.lrps2` at `870c205d99b756f93706f27bb8da31294668c0c8` (2026-12-16, “Sync of addon metadata translations”). Latest tag: `2.0.0.24-Piers`, dated 2026-12-12. GitHub has no published release object; the tag is the latest version marker.

The repository English PO currently has 367 entries while the current Weblate unit list has 358. All 358 Weblate contexts and source strings match the English file; nine additional repository entries are not yet present in Weblate and were not uploaded.

## Results

The complete Swedish file was reviewed against the current English strings and `settings.xml`. **357 strings changed: 355 new translations and 2 corrected existing translations.** The third pre-existing translation was already correct. All changes were sent via the Kodi Weblate API, one unit at a time with a one-second interval.

After upload, the complete Weblate PO was downloaded and compared by context with the reviewed file: **358/358 units match exactly**.

| Swedish metric | Before | After |
|---|---:|---:|
| Translated | 3/358 (0.8%) | 358/358 (100%) |
| Fuzzy | 0 | 0 |
| Failing checks | 0 | 19 |
| Approved | 0 | 0 |
| New translations | 0 | 355 |
| Corrected existing translations | 0 | 2 |

## Validation

- `msgfmt --check --check-format`: full reviewed PO and delta pass.
- `l10n-lint --language sv --terminology` (no `--gtk`): full file and delta have 0 errors and 0 warnings. It reports informational source-equals-translation items for identifiers and proper names (OpenGL/BIOS/VR, ports, controller-button names, etc.).
- Custom full-file comparisons: all 358 contexts and source strings match; placeholders, markup, newlines, ampersands/accelerators, and numeric values match in all entries. No plural entries are present.
- Hunspell `sv_SE`: 192 tokens were flagged; all are documented as proper names, technical identifiers, runtime values, or compounds in `spell-exceptions.md` and `hunspell-unknown.txt`.
- `svlang check`: naturalness 10.0/10. Low-frequency terms are listed in `svlang-check.txt`; anglicism report is archived and was reviewed against the related PCSX2 term usage.
- Swedish TM: 36 exact-source PCSX2 matches were checked as contextually related suggestions; 22 exact matching translations remain in the final file. Other entries were translated or reviewed independently.
- Kodi Weblate returned no TBX terms on any of the 358 units and exposes no glossary component/API for this project (the project glossary lookup returned 404). TBX comparison was therefore unavailable; no uncertain TM suggestion was accepted.

## Remaining QA blocker

The API reports 19 failing-check flags after translation. The flagged units are proper names/technical labels or intentionally reused UI labels (`OpenGL`, `Vulkan`, `paraLLEl-GS`, `Automatic`/`Auto`, `Bob TFF/BFF`, `Normal`, product names, ports, `Dithering`, `On`/`Off`, and analog-button combinations). The API exposes only `has_failing_check`, not the check reasons. The Weblate browser page presented an automated browser-verification challenge, so individual check reasons could not be read. These flags are documented in `failing-units-after.json`; they were not suppressed or approved away. Project review is required and approval remains 0.

## Artifacts

Original server PO, English source PO, settings and add-on metadata, reviewed PO, 357-entry delta, full diff, before/after API unit and statistics snapshots, source/release information, and validation outputs are stored alongside this report. Credentials are excluded.
