# Verktygsunderlag – batch 0322

- **svlang:** radvis `skrivregler` med interpunktion aktiverad: 0 träffar. `svengelska` på blocket gav inga identifierade anglicismer; källans tekniska värden (t.ex. MQTT `off`, `on`, HVAC-lägen och `None`) behölls avsiktligt där de är kodvärden.
- **hunspell-sv:** flaggade två giltiga former i sitt sammanhang: `driftlägeskommando` och produktnamnsammansättningen `Skill-ljudfil`. De lades till i huvud-/utökad ordlista och regressionstäckning; samtliga 22 tester passerade och Hunspell flaggar nu inte orden. Ingen release skapades.
- **swedish-foss-terminology:** termbanken stöder bland annat den generiska användningen av `på/av-läge`; ingen HA-specifik post avgör MQTT-termerna här. Den tidigare granskade HA-minnesposten och termbanken använder `driftläge`.
- **swedish-tm:** samtliga 120 Lokalise-ID:n uppdaterades/verifierades i kanonisk HA-TMX. Ändringar och referenssynkningar ingår; TMX validerar strukturellt.
- **Manuell QA:** 120 poster, 0 tomma, plural- eller platshållarfel, 0 länk-/inline-kodavvikelser, 0 ogranskade flaggor. Jämförelse med båda 2026-11-26-snapshotarna: 0 skillnader före granskning.
