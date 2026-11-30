# Swedish translation memories

This repository contains English–Swedish translation memories in TMX format.
Entries are suggestions; verify them against the current source, project
terminology and interface context.

## Contents

- `Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx` is the current Lokalise-derived Home Assistant Core memory. The other dated files are earlier snapshots; `source-archive/` holds an archived snapshot.
- `Music-Assistant/sv-music-assistant-lokalise-verified-canonical.tmx` is the Lokalise-derived Music Assistant memory.
- Root-level `sv-*.tmx` files contain memories for other projects and collections.

The repository currently contains 22 TMX files, including historical snapshots. The canonical memories include review provenance and confirmed Lokalise identifiers. Some older Home Assistant entries retain their full source key because a Lokalise ID could not be confirmed; do not treat that key as an ID. Status metadata records saved and API-read-back translations, reviewed unchanged values and documented follow-ups. It does not replace checking the current source.

On 2026-11-30, the Home Assistant canonical TMX was reconciled with the fuller backup in `yeager/translations` and checked against live Lokalise values. It now contains 64,516 units. See `Home-Assistant/2026-11-30-canonical-core-tmx-cross-repository-reconciliation.md` and the batch 213 review record.

## Use

Import the relevant TMX file in a CAT tool or read it with a TMX-compatible
library. Check the source and target in context, preserving placeholders,
markup, shortcuts, line breaks and plural structure. A match from another
project or context is only a suggestion.
