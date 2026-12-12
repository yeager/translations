# Terminology and QA notes, batch 015

- Reviewed the remaining selected `src/gui` strings against `AstroCalcDialog.cpp`, `HelpDialog.cpp`, `SearchDialog.cpp`, `ConfigurationDialog.cpp` and `LocationDialog.cpp`.
- Standardized **Metons cykel** following Stockholm Observatory: https://ttt.astro.su.se/utbildning/astronom_termer.html
- Used **polavstånd**, attested in Swedish astronomy/navigation material: https://physics.gu.se/~tfams/Astro/Nav/KNordstrom.pdf
- Kept **inex** and **tritos** as established eclipse-cycle names. NASA lists both among eclipse periodicities: https://eclipse.gsfc.nasa.gov/SEsaros/SEperiodicity.html
- Clarified `PD (J2000)` as **Polavstånd (J2000)**; translated the keyboard key `Shift` as **Skift** and corrected eclipse phase descriptions.
- Added `J2000`, `polavstånd`, `förmörkelsefas`, `förmörkelsefasen`, `inex` and `tritos` to Hunspell-SV standard and expanded dictionaries and the reviewed term list; verified every form. Direct main commit `3df508c`.
- `svlang skrivregler`, `svlang svengelska` and `l10n-lint` report no errors or warnings. The lint's single informational source-equals-translation notice is for the untranslated proper cycle name `tritos`. Hunspell-SV reports no unknown terms. Focused/full POs compile with msgfmt.
- Excluded Sky Cultures, Planetary Features and constellation content.
