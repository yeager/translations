# 0 A.D. Mod Selector — Swedish review

Reviewed all 109 Swedish strings in the resource line by line. Corrected 42 strings, including inconsistent and incorrect uses of game mods, misleading wording in the mod.io disclaimer, several file retrieval errors, and interface labels. All 109 strings now have reviewer status in Transifex.

The project-specific Swedish TMX had no Mod Selector entries. General UI matches in the Transifex and Crowdin TMs were checked for common labels such as “Cancel”, “Download” and “Save”. Swedish FOSS terminology candidates were reviewed in gaming context; “mods” are rendered as “moddar” here, while “plugin” terminology is not applied to game modifications.

QA: 0 l10n-lint errors/warnings; svlang found no anglicisms or writing-rule issues and rated all longer texts 10/10; consistency check passed; GNU msgfmt reports 109 translated messages. Hunspell flags technical names, units, markup and domain compounds; no unverified word-list additions were made. Source placeholders and markup were preserved.

All changed targets and reviewer flags were read back from Transifex API.
