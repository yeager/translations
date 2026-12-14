# Hunspell review

The current `hunspell-sv` Swedish dictionary was run on all active targets and on the 267 added targets separately. The full catalog produced 75 unknown tokens; these were checked against their source rows. They fall into code/format placeholders, game/control names, MAME acronyms and identifiers, plus valid technical compounds. The list is in `hunspell-unknown-all.txt`. No unresolved ordinary Swedish spelling errors remain.

The new-row unknowns are detailed in `hunspell-unknown-new.txt`. Seven are printf fragments. The six remaining words are valid domain vocabulary or compounds: `filterfaser`, `GFX`, `Ljudmixer`, `styrspaksknapp`, `Tappkonfiguration`, and `Tilemap`. `GFX` and `Tilemap` are MAME graphics terms; the compounds were checked against source context.
