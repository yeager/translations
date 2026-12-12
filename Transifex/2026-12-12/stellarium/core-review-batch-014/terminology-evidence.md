# Terminology and QA notes, batch 014

- Reviewed the Planes plugin against `plugins/Planes/src/AircraftObject.cpp`, `AircraftObject.hpp`, `Planes.cpp`, `PlanesDialog.cpp` and `planesDialog.ui`.
- `Track` labels the aircraft's track/heading in degrees with a compass direction, so the Swedish label is **Kurs**. `Flight` displays the ADS-B callsign, so it is **Anropssignal**. `Vertical rate` is the vertical speed, translated **Vertikalhastighet**.
- Clarified the two distances: `Ground Range` → **Avstånd längs marken** and `Slant Range` → **Snedavstånd**. Corrected the status `idle` to **Inaktiv**.
- Replaced ambiguous “live” wording with **i realtid** where the source means a live feed. Used Swedish possessives and natural wording in the help text.
- Added `ADS-B`, `ADS-B-position`, `ADS-B-positioner`, `ICAO-identifierare`, `snedavstånd` and `Stellarium` to Hunspell-SV's standard and expanded dictionaries and reviewed-term list. Verified every form and the full candidate text; direct main commit `2f46dad`.
- `svlang skrivregler`, `svlang svengelska` and `l10n-lint` reported no issues. Hunspell-SV reports no unknown terms after the dictionary update. Focused and complete PO files compile with msgfmt.
- Excluded Sky Cultures, Planetary Features and constellation content.
