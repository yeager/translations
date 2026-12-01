# Verktygsunderlag

- **svlang:** `skrivregler --enable-interpunktion` och `svengelska` gav inga träffar.
- **hunspell-sv:** flaggade endast engelska identifierare/ord i kod och platshållarkontext (`available`, `entries`, `path`, `entity`, `zones`, `attributes`, `topic`, `verify`, `ssl`, `false`). Inga nya svenska ord behövde läggas till.
- **swedish-foss-terminology:** kontrollerade TBX och globala rättelser för termer. Inga exakta Home Assistant-termposter hittades för dessa UI-fraser; källkontext och HA-minnet styrde valet.
- **swedish-tm, HA-minne:** `Child lock` → `Barnlås`, `Nightlight` → `Nattlampa`, `Oscillation` → `Svängning`, `Verify SSL certificate` → `Verifiera SSL-certifikat`; `Konfigurationspost` och `enhetsspårare` används konsekvent. Ingen säker TM-post fanns för de nya fullständiga felmeddelandena.
