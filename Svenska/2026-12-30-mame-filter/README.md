# MAME PR 17151 – svenska systemfilter

Tre poster i kontexten machine-filter rättades i [PR 17151](https://github.com/mamedev/mame/pull/17151). ”Not BIOS” anger nu att systemet inte är ett BIOS-system. De två sparningsfiltren beskriver om tillstånd kan sparas. Kontexten kontrollerades mot src/frontend/mame/ui/utils.cpp.

Msgfmt rapporterade 1 535 översatta meddelanden. L10n-lint, svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes för ändringarna. Lint rapporterade noll fel och varningar. Den inskickade filen återlästes byte för byte. MAME-gränssnittet kördes inte.
