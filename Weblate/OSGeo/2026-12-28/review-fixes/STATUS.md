# OSGeo – kompletterande granskning

2026-12-28. Rättade geografiska objekt som felaktigt kallats funktioner i GRASS, PostGIS och OSGeoLive. GRASS: 63 + 142 + 32 rättningar i huvudkomponenterna och samma källmatchade rättningar i vardera 8.5 och 8.6. PostGIS Manual: 10 rättningar. OSGeoLive: en vardera i naturalearth_overview och pygeoapi_quickstart. Inga nya översättningar i denna omgång.

Alla ändrade strängar återlästes och jämfördes med serverfilerna. msgfmt godkände samtliga tio GRASS/PostGIS-serverfiler. l10n-lint kördes utan --gtk och gav 0 fel för dessa filer, med kvarvarande varningar. Hunspell sv_SE kontrollerade deltan, där bland annat namn, tekniska identifierare och sammansättningar gav träffar. OSGeoLive-deltan kontrollerades med msgfmt och l10n-lint.

Fullständig manuell radgranskning av äldre översättningar återstår. Weblates kontrollmarkeringar kvarstår och omfattar även tekniska namn och markup. Redmarkerade projekt har lämnats orörda enligt tidigare instruktion.
