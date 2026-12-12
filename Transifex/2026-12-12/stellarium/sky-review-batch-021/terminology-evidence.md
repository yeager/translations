# Terminology and source evidence — Stellarium sky review batch 021

- Scope is the separate `stellarium-sky` resource: common names and labels for stars, planets, moons and deep-sky objects. The 88 `Genitive name of constellation` entries were left untouched, as were the separate Sky Cultures and Planetary Features resources.
- Used `nebulosa` for Nebula and `galax` for Galaxy; used Swedish `hop` / object names ending in `-hopen` for astronomical Cluster labels. Swedish astronomy sources use `Orionnebulosan` and `Vildandshopen`: SAAF [SAAF-listan](https://www.saaf.se/saaf-listan/) and ESO [Vildandshopen](https://messenger.eso.org/public/sweden/images/eso1430a/).
- `Falcated` is rendered as `skärformade` in the historical nickname, not the unrelated Swedish-looking form `fals`.
- `Indépendance` is an IAU exoplanet name whose in-file translator comment ties it to Haitian independence; translated as `Självständighet`. `Sterrennacht` means “Starry Night” in its in-file comment and is translated as `Stjärnenatt`.
- Preserved names and catalog identifiers where source comments identify proper names. `Merga` is a star name, so the `svengelska` match is a false positive. Restored the apostrophe in source spelling `Koyopa'`.
- Exact source references and per-string rationale are in `corrections.tsv` and `candidates.json`.
