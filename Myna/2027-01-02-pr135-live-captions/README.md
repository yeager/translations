# Myna Swedish follow-up

Reviewed the changed Swedish catalogs in [PR 135](https://github.com/canonical/myna/pull/135). The active catalog entries total 898 for Config, 70 for Desktop and 26 for Orchestrator. Obsolete entries were excluded from the semantic checks.

Corrected “direktexten” in the Pango font setting to “undertexterna i realtid”, matching the source's live captions. The fix was committed to the PR branch as 167af75eeb8d1afe51baca3026134464b6d504c0 and the PR head was verified.

GNU msgfmt passed for the changed catalog. The focused entry was checked with l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology. The terminology hits are contextual and did not require changes. This targeted review does not establish a complete manual review of all 994 active entries. No lab test or live desktop run was performed.
