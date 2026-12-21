# Argos — Hosted Weblate review (2026-12-22)

## Activity and source check

Current latest upstream release is v1.19.7, published 2026-12-19. The project is active and within the requested 24-month window. Compared source code between v1.19.3 and v1.19.7. The only source-side localization-adjacent change was removal of an old Norwegian catalog; no new application translation strings were introduced. The release changes are not missing from the current Swedish component.

Before editing, recorded the current component list, lock status, Swedish statistics and complete Swedish component files. The full English-language translation file endpoint is not registered (Weblate returns `not_found`); current source strings are preserved in the per-unit API snapshot. The application source code at the saved checkout and current release history were inspected for context.

## Main component `argos`

Before: 173/173 translated, 0 fuzzy, 2 failing-check flags. After: 173/173 translated, 0 fuzzy, 2 failing-check flags. Four existing translations were corrected and uploaded using the Weblate file-import API; each exact target was read back from its unit:

- `Go to home` → `Gå till startsidan` (title-bar tooltip)
- `Add stream to tracklist…` → `Lägg till en ström i spårlistan…`
- `Add stream to playlist…` → `Lägg till en ström i spellistan…`
- Wikipedia album-information setting → `Om albuminformation ska hämtas från Wikipedia och visas.`

The two remaining flags are `Albums` → `Album` (valid Swedish plural, same form as singular) and `Album` → `Album` (valid cognate and proper library label). Neither needs an artificial wording change.

Validation: full PO `msgfmt --check` passed (173 translated messages); full `l10n-lint` without `--gtk` has 0 errors/0 warnings; delta lint 0/0. `svlang` writing rules and anglicism checks are clean. Full-file placeholders, markup, newlines and accelerator checks passed. Hunspell flags were reviewed: remaining entries are Mopidy/MusicBrainz/Gtk product names and identifiers, `URI:er`, `JSON-RPC`, `href`, the `argos:` command URI, genitives and the compounds `historikspellista`/`historikspellistan`. No fuzzy entries or new untranslated strings.

## Glossary component `glossary`

Weblate statistics say 5/5, but all five Swedish target fields in the current TBX are empty. The author name `Matthias Meulien` is explicitly marked `Translation needed: No` and `read-only`; it remains blank. Four reviewed terms are `Playback` → `Uppspelning`, `Playlist` → `Spellista`, `tracklist` → `spårlista`, and `Track` → `Spår`.

Prepared the TBX delta and ran XML parsing, `l10n-lint` (the sole missing-translation error is the exempt proper-name entry), Hunspell and svlang; spelling and Swedish checks are clean for the four terms. Weblate rejected direct PUT and PATCH with “The string is read-only.” A TBX import was also queued but skipped all four term entries (accepted 0, skipped 4); exact API readback confirms no server change. This needs the project maintainer to grant glossary write access.

All original full Swedish files, current component/statistics/unit snapshots, reviewed PO/TBX, deltas, diffs, lint outputs and import/readback records are saved here. No API credentials are stored.
