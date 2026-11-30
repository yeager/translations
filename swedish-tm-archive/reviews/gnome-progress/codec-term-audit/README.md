# GNOME codec terminology sweep — 2026-11-29

The user specified Swedish **kodek** (singular) and **kodekar** (plural). Audited the current GNOME TM and all 387 eligible archived current-branch reviews (`main`, `master`, `gnome-51`). All plural `codecs` translations now use `kodekar` or a grammatical inflection. The only plural outliers were in GNOME Software `main/po`; updated `No addon codecs are available for the %s format.` to `Inga tilläggskodekar finns tillgängliga för formatet %s.` and `Codecs page` to `Sida om kodekar`. Also corrected the older singular compound `video-kodek` to `videokodek` in Video Trimmer and the awkward `kodek-kodning` in GNOME Commander Help to `kodning med kodek`.

During lint of the changed GNOME Software file, restored an English source URL that had been localized. The URL must remain byte-for-byte as in the source. All affected local reviewed files, diffs, module notes and inventory reports are in `translations/GNOME-granskning`. No GNOME submission was made; the three post-upload corrections to GNOME Software, plus the Video Trimmer and GNOME Commander corrections, are marked as awaiting submission.

## Validation

- GNOME Software current POT: 1,181 entries; SHA-256 `71a85fdc585c540bf5626aafb9c1ec970b64516f94d51d673fbb8df87379b7ab`.
- `msgcmp --use-fuzzy`: passed; `msgfmt --check --check-format`: passed.
- `l10n-lint`: 0 errors; 5 warnings are identical Swedish plural forms (`år`, `program`), valid invariant forms. Accelerator and boundary notices are informational.
- Hunspell: `videokodek` and `kodekar` accepted; `tilläggskodekar` is a valid productive Swedish compound not present in the installed dictionary.
- Plural-source audit of archived GNOME review files: 12 unique reviewed plural codec source entries, 0 remaining translation deviations.
- GNOME TM: 387 archived review catalogs imported; 12 singular pairs added, 254 reviewed translations updated, 774 plural pairs added. Plural forms are exported as separate TMX units with `plural-index` metadata.
- `msgfmt --check --check-format`, `xmllint --noout`, and `scripts/validate.py`: passed. Current repository totals are recorded in `stats.json`.
