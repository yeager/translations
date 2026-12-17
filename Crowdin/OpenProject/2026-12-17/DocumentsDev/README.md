# OpenProject Documents – dev locale

- Project 36223; file 7665, `/dev/documents/config/locales/en.yml`; active, no workflow.
- Latest stable release checked before this component: [OpenProject 18.0.2 (2026-12-09)](https://github.com/opf/openproject/releases/tag/v18.0.2). The component source is the current `dev` branch at `32a02a5965f71f08641c94e085887c1a0fdf9e61`.
- Before: 83/88 phrases, 478/508 words (94 %). After: 88/88 phrases, 508/508 words (100 %).
- Submitted 5 new phrases and 24 corrections to existing Swedish (31 forms; plural categories included). All 31 were read back by translation ID and rechecked in the Swedish language listing; exact matches, no blockers. Approvals remain 9/88 (3 %).
- Full-file validation: YAML/key structure passed; l10n-lint without `--gtk` has 0 errors/0 warnings on both complete file and delta; Hunspell flags only terms documented in `spelling-exceptions.md`; svlang 92/92 with zero naturalness flags; writing rules pass; TBX 7 terms/0 misses; placeholders, plural categories, markup, Markdown link targets, technical URL values and line breaks passed. TM audited 39,334 units; 0 candidates accepted automatically.
- Crowdin QA after upload: 70 passed, 18 failed. Remaining issues are duplicate flags on established repeated labels, spelling flags for valid names/compounds (documented), plus one transient spellcheck service error on string 1409856.
- Project status after: 11098/12261 phrases translated; 1163 phrases missing in 41 incomplete files.
- Crowdin’s native full-file download returned HTTP 403. The full English source came from the official `dev` commit. The Swedish full file was downloaded from the same commit once, but its raw copy was overwritten during assembly. `sv-upstream-reconstructed.yml` restores its values from saved Crowdin records and pre-review text; serialization may differ from the downloaded original, as documented in `source-reconstruction-note.md`.

Review artifacts include `sv.yml`, `reviewed-delta.json`, `reviewed-changes.diff`, validation, QA, exact upload receipts and source manifests.
