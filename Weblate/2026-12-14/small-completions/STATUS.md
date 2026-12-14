# Small Weblate completions — 2026-12-14

- ApkUp: translated the only non-empty untranslated glossary term, `Apps` → `Appar`. Three website units have empty English source and empty target, so they cannot be translated without upstream source text.
- Baresip: translated the new store metadata changelog entry `- Tried to prevent random startup related crash` → `- Försökte åtgärda sporadiska krascher vid start`.
- Both components allow direct translation for this account. API readback confirmed state 20 and exact target for both rows.
- QA: l10n-lint, svlang writing rules, svlang anglicism scan, Hunspell (primary and expanded Swedish dictionaries), Swedish-TM, and the Swedish FOSS term bank. No lint, spelling, or writing-rule findings. For `Apps`, the generic term bank gives `Program`, while exact Swedish-TM and ApkUp’s existing Swedish navigation label give `Appar`; the project-specific term was used.
