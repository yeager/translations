# Source context

Current source checkout: AnimatedArchitecture GitHub repository, commit `956bac6e08e2e4bd81c5960f6cc50243159c9543`. The source project uses a UTF-8 line-based localization parser that skips blank/comment lines and splits each entry at the first `=`.

- Core keys `powerblock_relocator`, `power_block_position`, and `power_block_location` refer to the plugin's movable control/redstone block. TBX glossary maps “power block” to `kraftblock`; reviewed targets follow it.
- `creator.base.confirm_structure_price.arg3.hint` and `creator.base.review_result.footer.arg1.hint` are cancel/abort buttons for the structure creation flow; both Swedish labels are natural.
- `Blocks to move: {0}` appears in the structure creator and command output; `Antal block att flytta: {0}` preserves the Java MessageFormat argument.
- Spigot GUI keys sort by UID; UID is a technical abbreviation, so capitalization is retained.
- User-facing command syntax uses visible metavariables such as `<playerName>` and `[permission]`; the delimiters and command identifiers are preserved while metavariable text is localized (`<spelarnamn>`, `[behörighet]`).
