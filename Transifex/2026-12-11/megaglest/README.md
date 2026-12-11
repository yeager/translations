# MegaGlest Transifex review — 2026-12-11

This is a continuing row-by-row review of the MegaGlest project (`o:megaglest:p:megaglest`), not a claim that the project is complete.

## Completed checkpoint

- Freshly fetched all 1,128 current translation records in 12 resources.
- Filled 870 blank strings across `Main language file` and `Megapack`: 70 exact reviewed-TM matches, three manually translated batches of 160 strings, and two 160-row Megapack batches covering configuration, units, factions, upgrades and commands.
- Verified all 870 values by exact API readback. The reviewer flag was not changed.
- Configuration values, font names, file paths, URLs and timing values were preserved verbatim. The linguistic strings received contextual Swedish translations, including the Egypt, Indian, Magic, Norsemen, Persian and Roman factions.
- QA: `msgfmt --check` passes; the combined 870-entry `l10n-lint` report has no errors or warnings; reviewed text batches score 10/10 in `svlang`. Placeholder and newline integrity were checked before upload. Exact source matches were checked against the Swedish FOSS terminology bank.
- Hunspell findings were technical identifiers, project/unit names and game-specific compounds. No word was added to the dictionary solely because it appeared in this catalog.
- The 870 verified source/target pairs are saved in the root of `yeager/swedish-tm`, both in the project TMX and the consolidated TMX.

Latest API census: 1,064 translated, 64 empty, 1,128 total, 12 resources. One record has the project's reviewed flag; no flags were changed during this pass. `live-rows.json` is the latest full source/target snapshot. Proposal files, preflight/readback evidence, QA output and scripts make this checkpoint reproducible. More rows remain; refresh API data before continuing because Transifex may change.
