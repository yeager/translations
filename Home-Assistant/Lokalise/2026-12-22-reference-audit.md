# Home Assistant reference translation audit — 2026-12-22

## Scope and method
Audited Home Assistant Core source revision `45570187c1096169efe67aad1dcf0890aef6f935` against current Lokalise Swedish and English translations. Source contains 19,392 reference edges. HA's translation download path recursively substitutes `[%key:<key>%]` references; reference targets are therefore used as the translation source.

## Findings
- 19,255 alias/owner pairs have identical English and Swedish values.
- 113 pairs have differing English source strings; many are distinct state labels mapped to shared common states. Swedish should follow the source reference in these cases.
- 7 Swedish mismatches were found and corrected.
- 17 referenced key names were absent from the local key index; skipped pending a current key-list refresh.
- No blank alias or owner translations among the fetched keys.

## Corrections
- Victron GX `entity::select::acsystem_mode::state::passthrough`: updated to the referenced common translation “Genomströmning”.
- Six Z-Wave service `entity_id::description` translations: replaced the incorrect `invoke_cc_api` chain with the direct `set_value` source reference.
- Lokalise readback confirmed all seven values now follow their source reference. The API resolves a marker to plain Swedish when its owner is a direct translation, and preserves a marker when the owner itself is a reference.

## QA
- Swedish TM: “Genomströmning” exact match.
- Swedish FOSS termbank: “Genomströmning” exact match.
- Hunspell: no issue for “Genomströmning”; reference syntax is key notation and not prose.
- l10n-lint and svlang apply to catalogs/prose rather than raw reference tokens; source-reference identity and API readback were used for the six key-reference fields.

No mass rewrite of the 19,255 already matching aliases was made. Existing Lokalise values are stored as resolved Swedish text; the HA source reference remains authoritative during export.
