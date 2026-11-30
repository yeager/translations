# Discourse release, batch 006

- 35 strings reviewed against fresh Crowdin sources and usage context; 39 Swedish forms prepared.
- Local Swedish Crowdin TMX supplied an exact match for “More options” → “Fler alternativ”; other queried phrases had no exact local match. Crowdin’s exact TM suggestion for the CSV warning was reviewed; the proposed singular form is newly translated, and the plural has a clearer natural phrasing.
- Existing “active user” singular suggestion (“%{formatted_number} aktiv användare”) was reviewed and retained; plural is “aktiva användare”. Existing fuzzy site-age plural “Skapad %{count} månader sedan” is being corrected to “Skapades för %{count} månader sedan”.
- Discourse glossary terminology applied, including “utmärkelse” for badge, “ämne” for topic and “insticksmodul” for plugin. ICU URLs, variables, branch names, placeholders, tags, and line breaks were checked exactly.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, and `svlang skrivregler` passed. `l10n-lint` reported one informational same-plurals note for “år”, which is the correct Swedish form for both singular and plural. Hunspell flags are names, placeholders, or compounds reviewed manually.
- Crowdin spellcheck flagged “CSV-filen” and “Säkerhetskopiefiler”; these are valid Swedish forms/compounds. QA preflight reported no duplicate-form blockers.
- Suggestions will be submitted without changing approval status; one exact pre-existing singular form will be retained.
