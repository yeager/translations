# Godot Editor and Properties review — 2026-12-06

- Downloaded full Hosted Weblate Swedish PO files for Godot Editor (6,583 entries) and Godot Properties (4,461 entries).
- Applied 37 Editor corrections and 3 Properties corrections. `asset` in game/content UI is `tillgång`; Godot `Resource` remains `resurs`. Editor fixes also repair a mipmap label, filesystem dock spelling, xcodebuild error capitalization, and three-letter repetitions in Swedish text.
- Uploaded complete catalogs through Hosted Weblate API and downloaded both complete files again. Verified every source and translation by entry index; 6,583 and 4,461 entries respectively, exact match to the submitted reviewed files.
- Changed-only catalogs are included for audit. `msgfmt --check` passed. `l10n-lint` capitalization check passed; terminology review reported only boundary guidance for source placeholders and the source `(Re)` notation. No Swedish letter triplets remain in Editor reviewed translations. `SSS` in the Properties acronym label is intentionally unchanged.
- Hunspell unknowns and `svlang` rare-word findings were reviewed as technical terms, placeholders, line-wrapping artifacts, and product labels (including shaders, tagname, xcodebuild, and mipmaps).
- Project status still has unfinished Documentation and Class Reference strings; see `documentation-review-2026-12-06/STATUS.md` and `review-20261204/STATUS.md`.
