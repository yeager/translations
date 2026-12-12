# Terminology and QA notes, batch 016

- Reviewed the selected core strings against `StarWrapper.hpp/.cpp`, `StelCore.cpp`, `StelObject.cpp`, `StelObjectMgr.cpp`, `Planet.cpp`, `Nebula.cpp`, `NomenclatureItem.cpp` and `StelUtils.cpp`.
- Standardized **Metons cykel**, and kept the eclipse-cycle names **inex** and **tritos** in Swedish text.
- Corrected Greek-letter names to Swedish forms where applicable: **Jota**, **My**, **Ny**, **Khi**, **Fi**, **Ypsilon**, **Omikron**, **Alfa**. The Royal Library's Greek alphabet table supports the Swedish names: https://metadatabyran.kb.se/download/18.44613d3618ee55a56597b58/1710172730722/Grekiska%20alfabetet.pdf; Landmäteriet's handbook also lists jota/my/ny/xi: https://www.lantmateriet.se/globalassets/om-lantmateriet/var-samverkan-med-andra/hmk/gamla-hmk-serien/hmk-geodesi_stom-1.pdf
- Hunspell-SV lacked **Khi**; added it to standard and expanded dictionaries and the reviewed term list; verified the batch without unknown terms. Direct main commit `c08504f`.
- `svlang skrivregler`, `svlang svengelska` and `l10n-lint` reported no issues. Focused and complete PO files compile with msgfmt.
- Excluded all constellation names and Sky Culture-specific text, along with Planetary Features.
