# Discourse release, batch 011

- 35 strings reviewed against freshly fetched Crowdin source and usage context; 38 Swedish forms prepared.
- Local Crowdin TMX exact match for “More options” → “Fler alternativ” was adopted. Existing Swedish branch translations were checked for “Trust levels” → “Förtroendenivåer”, “trust level” → “förtroendenivå”, and the exact badge visibility checkbox labels.
- The one/other forms for dashboard comparison periods are phrased with different word order because Swedish does not change the noun for these numbers; this avoids Crowdin treating an identical form as a duplicate. Each retains the same meaning.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell sv_SE, placeholder, and three-identical-letter checks passed. `l10n-lint` reports only expected consistency notes for the deliberately distinct plural phrasings.
- “IFRAME” and the Discourse product name remain unchanged. Suggestions will not change approval status.
- Crowdin QA flagged the product name “Discourse”, standard “JavaScript-API”, and valid Swedish compounds “Ämnestaggar”, “pushnotiser”, “omnämnandegränser”, “Förtroendenivåinställningarna” and “förtroendenivåsystem”. These were checked manually and retained.
