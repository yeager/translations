# Terminology and QA notes, batch 013

- Reviewed the Time Navigator strings against `plugins/TimeNavigator/src/gui/timeNavigatorDialog.ui`, `TimeNavigator.cpp`, `TimeNavigatorDialog.cpp` and shared AstroCalc source. Kept event labels and date phrases aligned with their UI role.
- Standardized Metonic cycle to **Metons cykel**, following Stockholm Observatory's astronomy glossary: https://ttt.astro.su.se/utbildning/astronom_termer.html
- Used **drakmånad** for draconic month. The Observatory glossary gives **drakmånad/nodmånad** and defines it by the Moon's passage relative to an orbital node. SAOB also attests **drakonisk månad**: https://www.saob.se/artikel/?pz=5&unik=D_1907-0200.opDK
- Localized decimal separators in the displayed day counts to Swedish comma notation (for example 27,21 and 365,25).
- Hunspell-SV had no entry for the verified forms **Meton/Metons**, **gaussiskt**, and **saros**. Added them to standard and expanded dictionaries, documented them in reviewed-custom-terms, and verified the forms; direct main commit `d6dd4f9`.
- `svlang skrivregler`, `svlang svengelska`, and `l10n-lint` reported no issues. Hunspell-SV reports no unknown words after the dictionary update. Focused and complete PO files both compile with msgfmt.
- Excluded Sky Cultures, Planetary Features and constellation content.
