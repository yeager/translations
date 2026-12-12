# Stellarium sky review batch 021

- Reviewed all 2060 in-scope entries in the `stellarium-sky` resource: common names and labels for stars, planets, moons, minor planets and deep-sky objects.
- Corrected 30 Swedish targets, including wrong astronomical object classes, spelling mistakes, an incomplete name and a lost apostrophe.
- Independent API readback confirmed all 2060 translations and `reviewed=true`. The complete downloaded 2,148-entry PO exactly matches the local after-review catalog.
- Resource status: 2060/2148 reviewed. The remaining 88 rows are the `Genitive name of constellation` entries; each was confirmed live unreviewed and unchanged.
- Excluded the separate Sky Cultures and Planetary Features resources, and all constellation names/genitives.
- QA: full and focused PO compile; `svenska skrivregler` pass; `l10n-lint` reports 0 errors and 0 warnings (42 informational catalog-name notices); `svengelska` flags only `Merga`, correctly retained as a proper star name. Hunspell-SV output is archived with the catalog context for its unfamiliar astronomical names.
- Project inventory: all 13 Stellarium Transifex resources checked. Eight other resources have no unreviewed translations. Remaining partial rows elsewhere are in the explicitly excluded core, constellation, Sky Cultures or Planetary Features scopes.
