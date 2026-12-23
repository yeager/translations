# Kodi mGBA, Swedish review

Date: 2026-12-23
Project/component: `kodi-add-ons-game/game.libretro.mgba`

## Activity and workflow

The component and project API metadata, current source, workflow, unit list, and Swedish statistics were captured before work. The upstream add-on source checkout is at commit `5c470ee1fd45939702e7de6d0b7778933be8044c` (2026-12-23). Kodi's add-on page lists version 0.11.0.58, released 2026-05-11: https://kodi.tv/addons/omega/game.libretro.mgba/ . The project requires translation review; component is unlocked. Direct source export and repository API endpoints returned 403, so English source was taken from the checked-out repository.

## Results

The full 75-unit Swedish file was reviewed against English source and `settings.xml`. Five editable strings were changed and uploaded: #30005, #30014, #30022, #30023, and #30077. All five API unit readbacks matched, then the full API PO export was compared with the reviewed PO: **75/75 units match**.

The `Addon Summary` unit (source `Nintendo - Game Boy Advance (mGBA)`) is read-only according to the API and could not be edited (HTTP 403 `The string is read-only`). It remains empty in both the server export and reviewed file. This is the remaining blocker; no attempt was made to circumvent the setting.

| Swedish metric | Before | After |
|---|---:|---:|
| Translated | 75/75 (100%) | 75/75 (100%) |
| Fuzzy | 0 | 0 |
| Failing checks | 2 | 1 |
| Approved | 0 | 0 |
| New translations | 0 | 0 |
| Corrected existing translations | 5 | 5 |

## Validation

- `msgfmt --check --check-format`: full reviewed PO and 5-entry delta pass.
- `l10n-lint --language sv --terminology` (without `--gtk`): delta has 0 errors and 0 warnings. Full file reports the known missing read-only summary and 20 warnings: 19 percentage-spacing warnings for numeric emulator option values, and one source punctuation mismatch on the solar-sensor help. The numeric values were preserved because they are program-defined option values; the user has accepted either `100%` or `100 %`. The source's `e.g:` punctuation is not required in the natural Swedish sentence.
- Placeholder/plural/markup/accelerator and technical-option parity: no changed program values or formatting tokens; full source/target entry parity verified by the complete 75-unit comparison.
- `svlang`: 19 percent-spacing warnings concern program-defined percentage options; names such as mGBA, Game Boy, Boktai, DMG, SGB, fps and `Autodetect` are expected proper/technical terms. `Autodetect` and the palette choices remain untranslated because the XML passes these exact strings to the emulator.
- Hunspell exceptions are recorded in `hunspell-unknown.txt`; they are project names, platform names, technical compounds, or values.
- Kodi TBX terminology was consulted during review; no uncertain TM suggestions were accepted automatically.

## Artifacts

Original server PO, English source PO, settings and add-on metadata, reviewed PO, delta, changed-string list, complete server readback, API workflow/statistics snapshots, and validation output are stored alongside this report. Credentials are not included.
